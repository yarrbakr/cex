#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cex_say_show -- TTS narration with synchronized Obsidian Advanced URI visuals.

Production version of the say_show prototype. Powers the /podcast skill: speak
text via edge-tts, optionally open a file in Obsidian, optionally jump to a
heading/line/percentage, optionally switch to graph view. ASCII-only, Windows-only.

Usage examples:
    python _tools/cex_say_show.py "Hello world"
    python _tools/cex_say_show.py --voice en-US-AriaNeural "Welcome to CEXAI"
    python _tools/cex_say_show.py --show "_courses/video_series/interview/int_ep01_what_is_cexai.md" --heading "Question 1: The Problem [0:30-2:30]" "Reading section one"
    python _tools/cex_say_show.py --config .cex/config/podcast_config.yaml --then-graph "Episode complete"
    python _tools/cex_say_show.py --graph
    python _tools/cex_say_show.py --vault-name myvault --search "8F pipeline"
    python _tools/cex_say_show.py --silent --show file.md --line 42
    python _tools/cex_say_show.py --manifest-file _courses/video_series/manifests/manifest_ep01.yaml --silent --dry-run-tour
    python _tools/cex_say_show.py --manifest-file _courses/video_series/manifests/manifest_ep01.yaml --dwell-ms 2500

Flags (full table):
    --voice ID            edge-tts voice ID (overrides env CEX_PODCAST_VOICE and config)
    --show PATH           File path to open in Obsidian (relative to vault root)
    --heading TEXT        Jump to heading inside --show file (Advanced URI heading=)
    --line N              Jump to line N inside --show file
    --pct N               Jump to N percent of --show file (0-100)
    --end                 Jump to end of --show file
    --scroll              Smooth scroll during narration (legacy; heading nav preferred)
    --graph               Switch to graph view (no narration unless text given)
    --then-graph          Switch to graph view AFTER narration completes
    --cmd-before ID       Obsidian command ID to run BEFORE narration (Advanced URI)
    --cmd-after ID        Obsidian command ID to run AFTER narration
    --search QUERY        Trigger Obsidian search panel with QUERY
    --silent              Skip TTS, only fire Obsidian navigation
    --manifest-file PATH  Tour-mode manifest YAML; fires companion URIs per anchor
    --dwell-ms N          Default dwell between companions (ms); manifest entries override
    --dry-run-tour        Print planned URI sequence without firing Obsidian or TTS
    --config PATH         YAML config (default: .cex/config/podcast_config.yaml)
    --vault-name NAME     Vault override (env CEX_VAULT_NAME > .obsidian parent dir)
    --output-dir PATH     Audio output directory (default: %TEMP%)

Exit codes:
    0  success
    1  user input error (missing text, vault not resolvable, bad path)
    2  dependency missing (edge-tts not importable, output dir not writable)
    3  TTS runtime failure (after retry)

Dependencies:
    edge-tts (pip install edge-tts) -- required for any narration
    Obsidian + Advanced URI plugin -- required for --heading and --cmd-* flags
    PowerShell with System.Windows.Media.MediaPlayer -- Windows-only playback

Platform: Windows-only per dr_podcast_stack DP3.
ASCII source per .claude/rules/ascii-code-rule.md.
Companion doc: _tools/cex_say_show.md.
"""
import argparse
import asyncio
import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.parse
from pathlib import Path
from typing import Optional

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_VOICE_FALLBACK = "en-US-GuyNeural"  # FALLBACK ONLY -- env/config wins
DEFAULT_CONFIG_PATH = REPO_ROOT / ".cex" / "config" / "podcast_config.yaml"
IS_WINDOWS = sys.platform == "win32"
IS_MAC = sys.platform == "darwin"


# ---------- configuration resolution (flag > env > config > fallback) ----------

def load_config(path: Optional[str]) -> dict:
    """Load YAML config. Tries explicit --config path, then default location."""
    candidates = []
    if path:
        candidates.append(Path(path))
    candidates.append(DEFAULT_CONFIG_PATH)
    for c in candidates:
        if c.exists():
            try:
                import yaml
                with open(c, "r", encoding="utf-8") as fh:
                    data = yaml.safe_load(fh) or {}
                return data if isinstance(data, dict) else {}
            except ImportError:
                print("[WARN] PyYAML not installed; ignoring --config", file=sys.stderr)
                return {}
            except Exception as e:
                print("[WARN] could not load %s: %s" % (c, e), file=sys.stderr)
                return {}
    return {}


def detect_vault_name(start: Path) -> Optional[str]:
    """Walk up from start looking for .obsidian/. Vault name = parent dir name."""
    cur = start.resolve()
    for _ in range(8):
        if (cur / ".obsidian").is_dir():
            return cur.name
        if cur.parent == cur:
            break
        cur = cur.parent
    return None


def resolve_vault(args: argparse.Namespace, config: dict) -> str:
    """Priority: --vault-name > env > config > .obsidian parent dir > fail."""
    if args.vault_name:
        return args.vault_name
    env_name = os.environ.get("CEX_VAULT_NAME")
    if env_name:
        return env_name
    cfg_name = config.get("vault_name")
    if cfg_name:
        return cfg_name
    detected = detect_vault_name(REPO_ROOT)
    if detected:
        return detected
    print(
        "[FAIL] Could not resolve vault name. Pass --vault-name NAME or set CEX_VAULT_NAME, "
        "or run from a directory under an Obsidian vault.",
        file=sys.stderr,
    )
    sys.exit(1)


def resolve_voice(args: argparse.Namespace, config: dict) -> str:
    """Priority: --voice > env > config voices.default > fallback."""
    if args.voice:
        return args.voice
    env_voice = os.environ.get("CEX_PODCAST_VOICE")
    if env_voice:
        return env_voice
    cfg_voice = (config.get("voices") or {}).get("default")
    if cfg_voice:
        return cfg_voice
    return DEFAULT_VOICE_FALLBACK


def resolve_output_dir(args: argparse.Namespace, config: dict) -> Path:
    """Priority: --output-dir > config > %TEMP%."""
    if args.output_dir:
        out = Path(args.output_dir)
    else:
        cfg_out = config.get("output_dir")
        out = Path(cfg_out) if cfg_out else Path(tempfile.gettempdir())
    out.mkdir(parents=True, exist_ok=True)
    if not os.access(str(out), os.W_OK):
        print("[FAIL] output dir not writable: %s" % out, file=sys.stderr)
        sys.exit(2)
    return out


# ---------- Obsidian process management (cross-OS, non-hardcoded) ----------

def _is_obsidian_running() -> bool:
    """Check if Obsidian process is alive. Cross-platform."""
    if IS_WINDOWS:
        r = subprocess.run(
            ["tasklist", "/FI", "IMAGENAME eq Obsidian.exe", "/NH"],
            capture_output=True, text=True,
        )
        return "Obsidian.exe" in r.stdout
    else:
        r = subprocess.run(["pgrep", "-x", "obsidian"], capture_output=True)
        return r.returncode == 0


def _find_obsidian_executable() -> Optional[str]:
    """Locate Obsidian without hardcoding. Returns path or None."""
    import shutil
    # 1. On PATH (works if user added it)
    found = shutil.which("obsidian")
    if found:
        return found
    if IS_WINDOWS:
        # 2. Desktop shortcut (common Windows install pattern)
        desktop_lnk = Path(os.environ.get("USERPROFILE", "")) / "Desktop" / "Obsidian.lnk"
        if desktop_lnk.exists():
            return str(desktop_lnk)
        # 3. Start menu shortcut
        appdata = os.environ.get("APPDATA", "")
        start_lnk = Path(appdata) / "Microsoft" / "Windows" / "Start Menu" / "Programs" / "Obsidian.lnk"
        if start_lnk.exists():
            return str(start_lnk)
        # 4. Common install locations (LocalAppData pattern for Electron apps)
        local = os.environ.get("LOCALAPPDATA", "")
        for candidate in [
            Path(local) / "Obsidian" / "Obsidian.exe",
            Path(local) / "Programs" / "Obsidian" / "Obsidian.exe",
            Path(os.environ.get("PROGRAMFILES", "")) / "Obsidian" / "Obsidian.exe",
        ]:
            if candidate.exists():
                return str(candidate)
    elif IS_MAC:
        app = Path("/Applications/Obsidian.app")
        if app.exists():
            return str(app)
    else:
        # Linux: flatpak, snap, or /usr/bin
        for candidate in [
            "/usr/bin/obsidian",
            "/snap/bin/obsidian",
        ]:
            if Path(candidate).exists():
                return candidate
        # flatpak
        r = subprocess.run(
            ["flatpak", "list", "--app", "--columns=application"],
            capture_output=True, text=True,
        )
        if r.returncode == 0 and "md.obsidian.Obsidian" in r.stdout:
            return "flatpak run md.obsidian.Obsidian"
    return None


def ensure_obsidian_running() -> None:
    """Launch Obsidian if not already running. Cross-OS, non-hardcoded."""
    if _is_obsidian_running():
        return
    exe = _find_obsidian_executable()
    if not exe:
        print("[WARN] Obsidian not found; visual navigation will be skipped.", file=sys.stderr)
        return
    print("[INFO] Launching Obsidian...", file=sys.stderr)
    if IS_WINDOWS:
        # .lnk files and .exe both work with Start-Process / os.startfile
        os.startfile(exe)
    elif IS_MAC:
        subprocess.Popen(["open", "-a", exe], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    else:
        if exe.startswith("flatpak"):
            parts = exe.split()
            subprocess.Popen(parts, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        else:
            subprocess.Popen([exe], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    # Give it time to initialize
    time.sleep(4)


# ---------- Obsidian navigation (Advanced URI when present, fallback otherwise) ----------

def has_advanced_uri() -> bool:
    """True if obsidian-advanced-uri is in .obsidian/community-plugins.json."""
    plugins_file = REPO_ROOT / ".obsidian" / "community-plugins.json"
    if not plugins_file.exists():
        return False
    try:
        with open(plugins_file, "r", encoding="utf-8") as fh:
            plugins = json.load(fh)
        return isinstance(plugins, list) and "obsidian-advanced-uri" in plugins
    except Exception:
        return False


def _fire_uri(uri: str) -> None:
    """Fire an obsidian:// URI. Cross-platform: webbrowser module handles protocol dispatch."""
    import webbrowser
    webbrowser.open(uri)


def _ps_fire(uri_expr: str) -> None:
    """Fire an obsidian:// URI via PowerShell expression (legacy, Windows-only path).
    Kept for backward compat but _fire_uri is preferred for new code."""
    if not IS_WINDOWS:
        # Extract the URI from the PS expression and use cross-platform path
        # This shouldn't normally be reached in new code paths
        ps_cmd = "$uri = %s; Write-Output $uri" % uri_expr
        r = subprocess.run(
            ["powershell", "-NoProfile", "-Command", ps_cmd],
            capture_output=True, text=True,
        )
        if r.returncode == 0 and r.stdout.strip():
            _fire_uri(r.stdout.strip())
        return
    ps_cmd = "$uri = %s; Start-Process -FilePath $uri" % uri_expr
    subprocess.Popen(
        ["powershell", "-NoProfile", "-Command", ps_cmd],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def _ps_str(s: str) -> str:
    """Quote a Python string as a PS single-quoted literal (escapes single quotes)."""
    return "'" + s.replace("'", "''") + "'"


def open_in_obsidian(file_path: str, vault: str) -> None:
    encoded = urllib.parse.quote(file_path.replace("\\", "/"), safe="")
    if has_advanced_uri():
        expr = (
            "'obsidian://advanced-uri?vault=' + " + _ps_str(vault)
            + " + [char]38 + 'filepath=' + " + _ps_str(encoded)
        )
    else:
        print("[WARN] Advanced URI plugin missing; using vanilla obsidian://open", file=sys.stderr)
        expr = (
            "'obsidian://open?vault=' + " + _ps_str(vault)
            + " + [char]38 + 'file=' + " + _ps_str(encoded)
        )
    _ps_fire(expr)


def open_at_heading(file_path: str, heading: str, vault: str) -> None:
    if not has_advanced_uri():
        print("[WARN] --heading requires Advanced URI plugin; falling back to plain open", file=sys.stderr)
        open_in_obsidian(file_path, vault)
        return
    fp = urllib.parse.quote(file_path.replace("\\", "/"), safe="")
    h = urllib.parse.quote(heading, safe="")
    expr = (
        "'obsidian://advanced-uri?vault=' + " + _ps_str(vault)
        + " + [char]38 + 'filepath=' + " + _ps_str(fp)
        + " + [char]38 + 'heading=' + " + _ps_str(h)
    )
    _ps_fire(expr)


def open_at_line(file_path: str, line: int, vault: str) -> None:
    if not has_advanced_uri():
        print("[WARN] --line requires Advanced URI plugin; falling back to plain open", file=sys.stderr)
        open_in_obsidian(file_path, vault)
        return
    fp = urllib.parse.quote(file_path.replace("\\", "/"), safe="")
    expr = (
        "'obsidian://advanced-uri?vault=' + " + _ps_str(vault)
        + " + [char]38 + 'filepath=' + " + _ps_str(fp)
        + " + [char]38 + 'line=' + " + str(max(line, 1))
    )
    _ps_fire(expr)


def run_obsidian_command(command_id: str, vault: str) -> None:
    if not has_advanced_uri():
        print("[WARN] --cmd-* requires Advanced URI plugin; skipping %s" % command_id, file=sys.stderr)
        return
    cmd = urllib.parse.quote(command_id, safe="")
    expr = (
        "'obsidian://advanced-uri?vault=' + " + _ps_str(vault)
        + " + [char]38 + 'commandid=' + " + _ps_str(cmd)
    )
    _ps_fire(expr)


def go_to_graph(vault: str) -> None:
    run_obsidian_command("graph:open", vault)


def search_obsidian(query: str) -> None:
    """Vanilla obsidian://search works without Advanced URI."""
    q = urllib.parse.quote(query, safe="")
    expr = "'obsidian://search?query=' + " + _ps_str(q)
    _ps_fire(expr)


# ---------- Tour Mode (manifest-driven companion navigation) ----------

def load_manifest(manifest_path: str) -> dict:
    """Load and validate a podcast tour manifest YAML.

    Returns a dict with keys: id, episode_id, script, anchors.
    Each anchor is {script_heading, companion: [...], go_to_graph?}.
    """
    try:
        import yaml
    except ImportError:
        print("[FAIL] PyYAML required for --manifest-file. Run: pip install pyyaml",
              file=sys.stderr)
        sys.exit(2)
    p = Path(manifest_path)
    if not p.exists():
        print("[FAIL] manifest file not found: %s" % manifest_path, file=sys.stderr)
        sys.exit(1)
    with open(p, "r", encoding="utf-8") as fh:
        data = yaml.safe_load(fh) or {}
    if not isinstance(data, dict):
        print("[FAIL] manifest is not a YAML mapping: %s" % manifest_path, file=sys.stderr)
        sys.exit(1)
    if "anchors" not in data or not isinstance(data["anchors"], list):
        print("[FAIL] manifest missing 'anchors' list: %s" % manifest_path, file=sys.stderr)
        sys.exit(1)
    return data


def run_tour(
    manifest: dict,
    vault: str,
    default_dwell_ms: int,
    dry_run: bool,
) -> None:
    """Walk the manifest: for each anchor, jump to script_heading then fire
    each companion URI with dwell. If dry_run, only print the plan."""
    script = manifest.get("script") or ""
    anchors = manifest.get("anchors") or []
    print("[TOUR] manifest=%s episode=%s anchors=%d"
          % (manifest.get("id", "?"), manifest.get("episode_id", "?"), len(anchors)),
          file=sys.stderr)
    for i, anchor in enumerate(anchors, 1):
        sh = anchor.get("script_heading") or ""
        companions = anchor.get("companion") or []
        print("[TOUR] anchor %d/%d -- %s (companions=%d)"
              % (i, len(anchors), sh, len(companions)), file=sys.stderr)
        if dry_run:
            print("  [PLAN] open script: %s @ %s" % (script, sh))
        else:
            if script and sh:
                open_at_heading(script, sh, vault)
                time.sleep(0.4)
        for c in companions:
            cf = c.get("file") or ""
            ch = c.get("heading") or ""
            dwell = int(c.get("dwell_ms") or default_dwell_ms)
            if dry_run:
                if ch:
                    print("  [PLAN] open companion: %s @ %s (dwell=%dms)" % (cf, ch, dwell))
                else:
                    print("  [PLAN] open companion: %s (dwell=%dms)" % (cf, dwell))
            else:
                if ch:
                    open_at_heading(cf, ch, vault)
                else:
                    open_in_obsidian(cf, vault)
                time.sleep(dwell / 1000.0)
        if anchor.get("go_to_graph"):
            if dry_run:
                print("  [PLAN] switch to graph view")
            else:
                go_to_graph(vault)
                time.sleep(0.4)


def line_count(file_path: str) -> int:
    """Count lines of file_path resolved against REPO_ROOT (vault root)."""
    try:
        full = REPO_ROOT / file_path
        with open(str(full), "r", encoding="utf-8", errors="replace") as fh:
            return sum(1 for _ in fh)
    except Exception:
        return 1


# ---------- TTS via edge-tts + PowerShell MediaPlayer ----------

async def _speak_once(text: str, voice: str, out_path: Path) -> None:
    try:
        import edge_tts
    except ImportError:
        print(
            "[FAIL] edge-tts not installed. Run: pip install edge-tts",
            file=sys.stderr,
        )
        sys.exit(2)
    communicate = edge_tts.Communicate(text=text, voice=voice)
    await communicate.save(str(out_path))


def _play_audio_blocking(out_path: Path) -> None:
    """Play mp3 and block until done. Cross-platform."""
    abs_path = str(out_path.resolve())
    if IS_WINDOWS:
        ps = (
            "Add-Type -AssemblyName presentationCore; "
            "$p = New-Object System.Windows.Media.MediaPlayer; "
            "$p.Open([Uri]::new('" + abs_path.replace("\\", "/") + "')); "
            "$p.Play(); "
            "Start-Sleep -Milliseconds 500; "
            "$tries = 0; "
            "while ($p.NaturalDuration.HasTimeSpan -eq $false -and $tries -lt 50) "
            "{ Start-Sleep -Milliseconds 100; $tries++ }; "
            "if ($p.NaturalDuration.HasTimeSpan) "
            "{ $dur = $p.NaturalDuration.TimeSpan.TotalMilliseconds; "
            "Start-Sleep -Milliseconds ([int]$dur) } "
            "else { Start-Sleep -Milliseconds 3000 }"
        )
        subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=False)
    elif IS_MAC:
        subprocess.run(["afplay", abs_path], check=False)
    else:
        # Linux: try mpv (lightweight), then ffplay, then aplay via sox
        for player in [["mpv", "--no-video", abs_path],
                       ["ffplay", "-nodisp", "-autoexit", abs_path],
                       ["play", abs_path]]:
            import shutil
            if shutil.which(player[0]):
                subprocess.run(player, check=False,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                return
        print("[WARN] No audio player found (tried mpv, ffplay, sox). "
              "Install one for playback.", file=sys.stderr)


async def speak(text: str, voice: str, output_dir: Path) -> None:
    """Render TTS to file and play. One retry on failure."""
    out_path = output_dir / ("cex_say_%d.mp3" % os.getpid())
    try:
        await _speak_once(text, voice, out_path)
    except Exception as e:
        print("[WARN] TTS failed (%s); retry in 2s" % e, file=sys.stderr)
        await asyncio.sleep(2)
        try:
            await _speak_once(text, voice, out_path)
        except Exception as e2:
            print("[FAIL] TTS retry failed: %s" % e2, file=sys.stderr)
            sys.exit(3)
    _play_audio_blocking(out_path)


async def scroll_during(file_path: str, vault: str, duration_s: float) -> None:
    """Legacy smooth-scroll: jumps every 0.8s. Heading nav is preferred (see DR)."""
    n = line_count(file_path)
    if n < 8:
        return
    interval = 0.8
    steps = max(int(duration_s / interval), 3)
    for step in range(1, steps + 1):
        await asyncio.sleep(interval)
        line = max(int(n * step / steps), 1)
        open_at_line(file_path, line, vault)


async def speak_and_scroll(text: str, voice: str, file_path: str, vault: str, output_dir: Path) -> None:
    word_count = max(len(text.split()), 1)
    est_duration = max(word_count / 2.5, 2.0)  # ~150 wpm
    open_at_line(file_path, 1, vault)
    await asyncio.sleep(0.4)
    scroll_task = asyncio.create_task(scroll_during(file_path, vault, est_duration))
    await speak(text, voice, output_dir)
    scroll_task.cancel()
    try:
        await scroll_task
    except asyncio.CancelledError:
        pass


# ---------- argparse + main ----------

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="cex_say_show",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        description=(
            "TTS narration with synchronized Obsidian Advanced URI visuals.\n"
            "Speak text, optionally open/scroll a file, optionally switch views."
        ),
        epilog=(
            "See _tools/cex_say_show.md for the canonical doc and exit codes.\n"
            "See .claude/skills/podcast.md for the /podcast skill that drives this."
        ),
    )
    p.add_argument("text", nargs="*", help="text to speak (omit for navigation-only)")
    p.add_argument("--voice", help="edge-tts voice ID; overrides env CEX_PODCAST_VOICE and config")
    p.add_argument("--show", help="file path to open in Obsidian (relative to vault root)")
    p.add_argument("--heading", help="heading to jump to inside --show file (Advanced URI)")
    p.add_argument("--line", type=int, help="line number to jump to inside --show file")
    p.add_argument("--pct", type=int, help="percentage position (0-100) inside --show file")
    p.add_argument("--end", action="store_true", help="jump to end of --show file")
    p.add_argument("--scroll", action="store_true", help="smooth-scroll during narration (legacy)")
    p.add_argument("--graph", action="store_true", help="switch to graph view (no narration unless text)")
    p.add_argument("--then-graph", dest="then_graph", action="store_true",
                   help="switch to graph view AFTER narration")
    p.add_argument("--cmd-before", dest="cmd_before",
                   help="Obsidian command ID to run BEFORE narration (Advanced URI)")
    p.add_argument("--cmd-after", dest="cmd_after",
                   help="Obsidian command ID to run AFTER narration")
    p.add_argument("--search", help="trigger Obsidian search panel with QUERY")
    p.add_argument("--silent", action="store_true", help="skip TTS even if text given")
    p.add_argument("--manifest-file", dest="manifest_file",
                   help="tour-mode manifest YAML; fires companion URIs per anchor")
    p.add_argument("--dwell-ms", dest="dwell_ms", type=int, default=3000,
                   help="default dwell between companions (ms); manifest entries override")
    p.add_argument("--dry-run-tour", dest="dry_run_tour", action="store_true",
                   help="print planned tour URI sequence without firing Obsidian or TTS")
    p.add_argument("--config", help="YAML config path (default: .cex/config/podcast_config.yaml)")
    p.add_argument("--vault-name", dest="vault_name",
                   help="vault override (default: env CEX_VAULT_NAME, then .obsidian parent dir)")
    p.add_argument("--output-dir", dest="output_dir",
                   help="audio output dir (default: config or %%TEMP%%)")
    return p


def main(argv: Optional[list] = None) -> int:
    args = build_parser().parse_args(argv)
    config = load_config(args.config)
    vault = resolve_vault(args, config)
    voice = resolve_voice(args, config)
    output_dir = resolve_output_dir(args, config)

    text = " ".join(args.text) if args.text else ""
    silent = args.silent or not text

    # Tour mode: a manifest drives the whole show (script jumps + companion URIs).
    # When --manifest-file is set we ignore --show/--heading and walk the manifest.
    if args.manifest_file:
        manifest = load_manifest(args.manifest_file)
        if not args.dry_run_tour:
            ensure_obsidian_running()
        run_tour(manifest, vault, args.dwell_ms, args.dry_run_tour)
        if not silent and not args.dry_run_tour:
            asyncio.run(speak(text, voice, output_dir))
        return 0

    # Ensure Obsidian is running before any visual navigation
    needs_obsidian = args.show or args.graph or args.then_graph or args.cmd_before or args.cmd_after or args.search
    if needs_obsidian:
        ensure_obsidian_running()

    # Graph-only: switch to graph and exit
    if args.graph and not text:
        go_to_graph(vault)
        return 0

    # Pre-narration command
    if args.cmd_before:
        run_obsidian_command(args.cmd_before, vault)
        time.sleep(0.3)

    # File navigation (heading > end > line > pct > plain open)
    if args.show:
        if args.heading:
            open_at_heading(args.show, args.heading, vault)
        elif args.end:
            open_at_line(args.show, line_count(args.show), vault)
        elif args.line is not None:
            open_at_line(args.show, args.line, vault)
        elif args.pct is not None:
            n = line_count(args.show)
            target = max(int(n * max(min(args.pct, 100), 0) / 100), 1)
            open_at_line(args.show, target, vault)
        else:
            open_in_obsidian(args.show, vault)
        time.sleep(0.4)

    if args.search:
        search_obsidian(args.search)
        time.sleep(0.4)

    # Narration
    if not silent:
        if args.scroll and args.show:
            asyncio.run(speak_and_scroll(text, voice, args.show, vault, output_dir))
        else:
            asyncio.run(speak(text, voice, output_dir))

    # Post-narration command
    if args.cmd_after:
        time.sleep(0.3)
        run_obsidian_command(args.cmd_after, vault)

    if args.then_graph:
        time.sleep(0.3)
        go_to_graph(vault)

    return 0


if __name__ == "__main__":
    sys.exit(main())
