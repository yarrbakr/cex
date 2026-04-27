#!/usr/bin/env python3
# -*- coding: ascii -*-
"""CEX Native Hooks -- single entry point for Claude Code (and runtime-agnostic) hooks.

Wired by .claude/settings.json. Detects CEX_NUCLEUS env to scope behavior.
Runtime-agnostic: gemini/codex/ollama boot wrappers call the same entry via
`python _tools/cex_hooks_native.py <event>` so every runtime gets identical side effects.

Events:
  pre-tool-use    -- before Bash|WebFetch|Write: quota check, audit, council preview
  post-tool-use   -- after Write|Edit: compile/score/index/wikilink/lint fan-out
                     also appends to skill trace JSONL and 8F marker compliance
  post-compact    -- after context compaction: decay memory ages
  session-start   -- on session boot: 6-tool fan-out (bootstrap, doctor, quota,
                     intent warmup, capability refresh, 8F enforcer session init)
  stop            -- on session stop: auto-emit signal + skill autocreate scan

Exit codes:
  0 = OK (always; hooks must never break the session)
  non-zero reserved for hard aborts (not used today)
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOOK_LOG = ROOT / ".cex" / "runtime" / "hook_log.jsonl"
HOOK_LOG.parent.mkdir(parents=True, exist_ok=True)
_TRACES_DIR = ROOT / ".cex" / "runtime" / "traces"
_8F_STATE_DIR = ROOT / ".cex" / "runtime" / "8f_state"
_SESSION_ID = os.environ.get("CEX_SESSION_ID") or os.environ.get("CEX_NUCLEUS", "n07")

_F_MARKER_RE = re.compile(r"===\s*(F[1-8])(?:[a-z])?\s*[A-Z]*\s*===")


def _rotate_hook_log(max_bytes: int = 512_000, keep_lines: int = 200) -> None:
    """Rotate hook log if it exceeds max_bytes, keeping the last keep_lines."""
    try:
        if not HOOK_LOG.exists():
            return
        if HOOK_LOG.stat().st_size <= max_bytes:
            return
        lines = HOOK_LOG.read_text(encoding="utf-8").splitlines()
        tail = lines[-keep_lines:] if len(lines) > keep_lines else lines
        HOOK_LOG.write_text("\n".join(tail) + "\n", encoding="utf-8")
    except Exception:
        pass


def _log(event: str, payload: dict) -> None:
    try:
        _rotate_hook_log()
        line = {
            "event": event,
            "nucleus": os.environ.get("CEX_NUCLEUS", "unknown"),
            "runtime": os.environ.get("CEX_RUNTIME", "claude"),
            "payload": payload,
        }
        with HOOK_LOG.open("a", encoding="utf-8") as f:
            f.write(json.dumps(line, ensure_ascii=False) + "\n")
    except Exception:
        pass


def _run(cmd: list[str], timeout: int = 20) -> tuple[int, str]:
    """Synchronous subprocess runner. Returns (rc, combined_output).

    Article Sec 3.2 ("Always attach stderr on failure"): on non-zero rc,
    output is `stdout + '--- stderr ---' + stderr` so the agent can
    distinguish channels. On success, stderr is suppressed (matches the
    article's "stderr is what the agent needs MOST when a command fails"
    phrasing). Empty stderr collapses to no-op either way.
    """
    try:
        r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=timeout)
        out = r.stdout or ""
        err = (r.stderr or "").rstrip()
        if r.returncode != 0 and err:
            sep = "" if (out == "" or out.endswith("\n")) else "\n"
            return r.returncode, f"{out}{sep}--- stderr ---\n{err}"
        return r.returncode, out
    except Exception as e:
        return 1, str(e)


def _run_detached(cmd: list[str]) -> bool:
    """Fire-and-forget background subprocess. Returns True if spawn succeeded.

    Uses platform-appropriate detachment so the parent hook can exit immediately
    without waiting for children. Stdout/stderr discarded; tools should write
    their own state files. Errors swallowed -- hooks must never block.
    """
    try:
        if sys.platform == "win32":
            flags = 0
            if hasattr(subprocess, "DETACHED_PROCESS"):
                flags |= subprocess.DETACHED_PROCESS
            if hasattr(subprocess, "CREATE_NEW_PROCESS_GROUP"):
                flags |= subprocess.CREATE_NEW_PROCESS_GROUP
            subprocess.Popen(
                cmd,
                cwd=ROOT,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                stdin=subprocess.DEVNULL,
                creationflags=flags,
                close_fds=True,
            )
        else:
            subprocess.Popen(
                cmd,
                cwd=ROOT,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                stdin=subprocess.DEVNULL,
                start_new_session=True,
                close_fds=True,
            )
        return True
    except Exception as e:
        _log("async-spawn-fail", {"cmd": cmd[:3], "error": str(e)[:200]})
        return False


def _stdin_payload() -> dict:
    if sys.stdin.isatty():
        return {}
    try:
        raw = sys.stdin.read()
        return json.loads(raw) if raw.strip() else {}
    except Exception:
        return {}


def _has_frontmatter(p: Path) -> bool:
    """Return True if file's first non-empty line is `---`."""
    try:
        with p.open("r", encoding="utf-8", errors="replace") as f:
            for _ in range(3):
                line = f.readline()
                if not line:
                    return False
                if line.strip() == "---":
                    return True
                if line.strip():
                    return False
        return False
    except Exception:
        return False


def _extract_kind(head: str) -> str:
    """Pull `kind: X` from frontmatter head."""
    for ln in head.splitlines()[:30]:
        s = ln.strip()
        if s.startswith("kind:"):
            return s.split(":", 1)[1].strip()
    return "unknown"


def _tool_exists(name: str) -> bool:
    """Check if a _tools/<name> python script exists."""
    return (ROOT / "_tools" / name).exists()


def _track_8f_markers(text: str, session_id: str) -> None:
    """Parse stdout for `=== F1 CONSTRAIN ===` style markers, log compliance."""
    if not text or not session_id:
        return
    matches = _F_MARKER_RE.findall(text)
    if not matches:
        return
    try:
        _8F_STATE_DIR.mkdir(parents=True, exist_ok=True)
        sf = _8F_STATE_DIR / f"{session_id}.json"
        if sf.exists():
            try:
                state = json.loads(sf.read_text(encoding="utf-8"))
            except Exception:
                state = {}
        else:
            state = {}
        if "session_id" not in state:
            state["session_id"] = session_id
        if "stages" not in state:
            state["stages"] = {}
        if "last_seen" not in state:
            state["last_seen"] = {}
        now = time.time()
        for stage in matches:
            state["stages"][stage] = state["stages"].get(stage, 0) + 1
            state["last_seen"][stage] = now
        state["last_update"] = now
        sf.write_text(json.dumps(state, indent=2), encoding="utf-8")
    except Exception:
        pass


def _get_last_session_score(session_id: str) -> float | None:
    """Best-effort read of last quality score from 8F state file."""
    try:
        sf = _8F_STATE_DIR / f"{session_id}.json"
        if not sf.exists():
            return None
        st = json.loads(sf.read_text(encoding="utf-8"))
        v = st.get("last_score")
        return float(v) if v else None
    except Exception:
        return None


def post_tool_use() -> int:
    payload = _stdin_payload()
    tool_name = payload.get("tool_name") or ""
    tool_input = payload.get("tool_input") or {}
    tool_response = payload.get("tool_response") or {}
    path = tool_input.get("file_path") or tool_input.get("path") or ""

    # Skill trace: append tool call to session JSONL
    try:
        _TRACES_DIR.mkdir(parents=True, exist_ok=True)
        trace_path = _TRACES_DIR / f"trace_{_SESSION_ID}.jsonl"
        entry = {
            "ts": time.time(),
            "tool": tool_name,
            "path": path,
            "nucleus": os.environ.get("CEX_NUCLEUS", "n07"),
        }
        with trace_path.open("a", encoding="ascii", errors="replace") as tf:
            tf.write(json.dumps(entry) + "\n")
    except Exception:
        pass

    # F-stage marker tracking (Wave 7 prep)
    try:
        out_text = tool_response.get("stdout", "") if isinstance(tool_response, dict) else ""
        if out_text:
            _track_8f_markers(out_text, _SESSION_ID)
    except Exception:
        pass

    if not path:
        _log("post-tool-use", {"skipped": "no_path", "tool": tool_name})
        return 0

    p = Path(path)
    suffix = p.suffix.lower()
    s_path = str(p)
    norm_path = s_path.replace("\\", "/")

    # ASCII safety on executable code (.py .ps1 .sh .cmd .bat)
    if suffix in {".py", ".ps1", ".sh", ".cmd", ".bat"}:
        rc, _ = _run(
            ["python", "_tools/cex_sanitize.py", "--check", "--scope", s_path],
            timeout=12,
        )
        _log("post-tool-use", {"action": "sanitize-check", "path": s_path, "rc": rc})

    # Builder ISO smart trigger -- spawn full doctor in background (no --partial flag exists)
    if "/archetypes/builders/" in norm_path and suffix == ".md":
        _run_detached(["python", "_tools/cex_doctor.py"])
        _log("post-tool-use", {"action": "doctor-spawn", "path": s_path})

    # General artifact (.md with frontmatter): synchronous compile + async fan-out
    if suffix == ".md" and _has_frontmatter(p):
        rc, _ = _run(["python", "_tools/cex_compile.py", s_path], timeout=30)
        _log("post-tool-use", {"action": "compile", "path": s_path, "rc": rc})

        # F3b PERSIST: entity references
        try:
            if p.exists():
                head = p.read_text(encoding="utf-8", errors="replace")[:1500]
                if "## Entities" in head or "entity:" in head or "entities:" in head:
                    kind_val = _extract_kind(head)
                    _run(
                        [
                            "python", "_tools/cex_memory_update.py",
                            "--builder", kind_val + "-builder",
                            "--type", "reference",
                            "--observation", "F3b inline: entity refs in " + s_path,
                            "--pattern", "entity-bearing artifact",
                            "--confidence", "0.6",
                            "--outcome", "SUCCESS",
                        ],
                        timeout=10,
                    )
                    _log("post-tool-use", {"action": "f3b_persist", "path": s_path})
        except Exception:
            pass

        # Wave 3 fan-out: detached background tools (fire-and-forget)
        spawned = []
        if _tool_exists("cex_score_python.py"):
            if _run_detached(["python", "_tools/cex_score_python.py", s_path]):
                spawned.append("score")
        if _tool_exists("cex_wikilink.py"):
            if _run_detached(["python", "_tools/cex_wikilink.py", "--file", s_path, "--apply"]):
                spawned.append("wikilink")
        if _tool_exists("cex_semantic_lint.py"):
            if _run_detached(["python", "_tools/cex_semantic_lint.py", "--file", s_path]):
                spawned.append("lint")
        if _tool_exists("cex_8f_tagger.py"):
            if _run_detached(["python", "_tools/cex_8f_tagger.py", "--apply", "--scope", s_path]):
                spawned.append("8f_tag")
        _log("post-tool-use", {"action": "fanout", "tools": spawned, "path": s_path})

    # Kinds registry change
    if p.name == "kinds_meta.json":
        rc, _ = _run(["python", "_tools/cex_kind_register.py", "--validate"], timeout=15)
        _log("post-tool-use", {"action": "kind-register-validate", "rc": rc})

    if suffix not in {".py", ".ps1", ".sh", ".cmd", ".bat", ".md"} and p.name != "kinds_meta.json":
        _log("post-tool-use", {"skipped": "unsupported_suffix", "path": s_path})
    return 0


def pre_tool_use() -> int:
    """Layer 3 PreToolUse safety: log + selective pre-checks, never blocks by default."""
    payload = _stdin_payload()
    tool_name = payload.get("tool_name") or ""
    tool_input = payload.get("tool_input") or {}

    _log("pre-tool-use", {"tool": tool_name, "session": _SESSION_ID})

    # Skill auto-fire telemetry (DP1: hook_proxy via PreToolUse).
    # Captures every Skill invocation without touching skill files.
    # Result lands in .cex/runtime/skill_log.jsonl alongside hook_log.
    if tool_name == "Skill":
        skill_id = (tool_input.get("skill") or tool_input.get("name") or "unknown")[:80]
        skill_args = (tool_input.get("args") or "")[:200]
        try:
            _run(
                ["python", "_tools/cex_skill_log.py", skill_id,
                 "--session", _SESSION_ID,
                 "--note", skill_args],
                timeout=5,
            )
        except Exception:
            pass  # Best-effort; never block skill invocation.

    # Bash dispatch.sh -> quota cache check (fast, advisory only)
    if tool_name == "Bash":
        cmd = (tool_input.get("command") or "")[:500]
        if "dispatch.sh" in cmd and ("grid" in cmd or "solo" in cmd or "swarm" in cmd):
            rc, _ = _run(
                ["python", "_tools/cex_quota_check.py", "--all", "--use-cache", "300"],
                timeout=10,
            )
            _log("pre-tool-use", {"action": "quota-check", "rc": rc, "dispatch": True})

    # WebFetch -> log (audit trail; brand/security extension future)
    if tool_name == "WebFetch":
        url = (tool_input.get("url") or "")[:200]
        _log("pre-tool-use", {"action": "webfetch-audit", "url": url})

    # F7c COUNCIL auto-trigger preview: log if last score >= 9.5
    last_score = _get_last_session_score(_SESSION_ID)
    if last_score is not None and last_score >= 9.5:
        _log("council-auto-trigger", {"score": last_score, "tool": tool_name})

    return 0


def post_compact() -> int:
    rc, _ = _run(["python", "_tools/cex_memory_age.py", "--decay"], timeout=30)
    _log("post-compact", {"rc": rc})
    return 0


def session_start() -> int:
    """Layer 1 SessionStart: 6-tool fan-out + nudge. Each call short-timeout, never blocks.

    Per-step rc is logged but never propagates upward; non-zero is treated as a
    soft skip (logs `degraded: true`). v1.1.0 contract: hook itself ALWAYS returns 0.
    """
    # Existing: preflight stats (read-only cache health) + nudge.
    # Note: --quick is not a real flag on cex_preflight.py; --stats is the
    # correct read-only fast path. Fixed in v1.1.0.
    rc, _ = _run(["python", "_tools/cex_preflight.py", "--stats"], timeout=20)
    _log("session-start", {"step": "preflight", "rc": rc, "degraded": rc != 0})
    _run(["python", "_tools/cex_nudge.py", "check", "--session", _SESSION_ID], timeout=10)

    # Wave 2 fan-out: best-effort, short timeout each, log per-step.
    # quota_cache requires --all (or --cli); previous form invoked without
    # either and exited non-zero. v1.2.0 fix.
    fanout: list[tuple[str, list[str], int]] = [
        ("bootstrap_check",     ["python", "_tools/cex_bootstrap.py", "--check"],                                  8),
        ("doctor_quick",        ["python", "_tools/cex_doctor.py"],                                                10),
        ("quota_cache",         ["python", "_tools/cex_quota_check.py", "--all", "--cache", "--use-cache", "300"], 12),
        ("intent_warmup",       ["python", "_tools/cex_intent_resolver.py", "--test"],                             8),
        ("capability_refresh",  ["python", "_tools/cex_capability_index.py", "--dry-run"],                         10),
        ("8f_enforcer_session", ["python", "_tools/cex_8f_enforcer.py", "--session", "new"],                       10),
    ]
    for name, cmd, t in fanout:
        # Skip if tool missing (defensive -- pre-Wave 7 builds may lack 8f_enforcer)
        if not _tool_exists(cmd[1].split("/")[-1]):
            _log("session-start", {"step": name, "skipped": "tool_missing"})
            continue
        try:
            rc, _ = _run(cmd, timeout=t)
            _log("session-start", {"step": name, "rc": rc, "degraded": rc != 0})
        except Exception as exc:
            # Never propagate sub-tool failures; log and continue.
            _log("session-start", {"step": name, "skipped": "exception", "reason": str(exc)[:200]})
    return 0


def _persist_from_signal(signal_path: str) -> None:
    """F3b PERSIST: extract artifact from last commit, persist entities/learnings."""
    try:
        rc, last_files = _run(
            ["git", "diff", "--name-only", "HEAD~1", "HEAD", "--diff-filter=AM"],
            timeout=10,
        )
        if rc != 0 or not last_files.strip():
            _log("f3b_persist", {"skipped": "no_recent_artifacts"})
            return

        artifacts = [
            f for f in last_files.strip().splitlines()
            if f.strip().endswith(".md") and not f.strip().startswith(".")
        ]
        if not artifacts:
            _log("f3b_persist", {"skipped": "no_md_artifacts_in_commit"})
            return

        persisted = 0
        for art_path in artifacts[:5]:
            art_file = ROOT / art_path.strip()
            if not art_file.exists():
                continue
            try:
                content = art_file.read_text(encoding="utf-8", errors="replace")[:2000]
            except Exception:
                continue

            has_entities = (
                "## Entities" in content
                or "entity:" in content
                or "entities:" in content
            )
            if not has_entities:
                continue

            kind_line = _extract_kind(content)
            rc2, _ = _run(
                [
                    "python", "_tools/cex_memory_update.py",
                    "--builder", kind_line + "-builder",
                    "--type", "reference",
                    "--observation", "F3b auto-persist: entity references in " + art_path.strip(),
                    "--pattern", "entity-bearing artifact at " + art_path.strip(),
                    "--confidence", "0.7",
                    "--outcome", "SUCCESS",
                ],
                timeout=15,
            )
            if rc2 == 0:
                persisted += 1

        _log("f3b_persist", {
            "action": "f3b_persist",
            "artifacts_scanned": len(artifacts),
            "persisted": persisted,
            "signal": signal_path,
        })
    except Exception as e:
        _log("f3b_persist", {"error": str(e)})


def stop() -> int:
    nucleus = os.environ.get("CEX_NUCLEUS", "").lower()
    if not nucleus or nucleus == "n07":
        _log("stop", {"skipped": "no_nucleus_or_n07"})
    else:
        try:
            sys.path.insert(0, str(ROOT))
            from _tools.signal_writer import write_signal  # noqa: WPS433
            write_signal(nucleus, "complete", float(os.environ.get("CEX_QUALITY", "9.0")))
            _log("stop", {"signaled": nucleus})
            _persist_from_signal(nucleus)
        except Exception as e:
            _log("stop", {"error": str(e)})
    # Skill autocreate: scan recent traces for skill candidates
    _run(
        ["python", "_tools/cex_skill_autocreate.py", "--scan-recent", "--since", "8h"],
        timeout=30,
    )
    return 0


EVENTS = {
    "pre-tool-use": pre_tool_use,
    "post-tool-use": post_tool_use,
    "post-compact": post_compact,
    "session-start": session_start,
    "stop": stop,
}


def main(argv: list[str]) -> int:
    usage = "usage: cex_hooks_native.py {pre-tool-use|post-tool-use|post-compact|session-start|stop}\n"
    if len(argv) < 2:
        sys.stderr.write(usage)
        return 0
    if not argv[1].startswith("-") and argv[1] not in EVENTS:
        sys.stderr.write(usage)
        return 0

    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "event",
        nargs="?",
        help="Hook event to execute.",
    )
    parsed, _ = parser.parse_known_args(argv[1:])
    try:
        return EVENTS[parsed.event]()
    except Exception as e:
        _log(parsed.event, {"fatal": str(e)})
        return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
