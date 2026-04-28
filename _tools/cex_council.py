#!/usr/bin/env python3
"""cex_council.py -- Cross-provider judging council wrapper.

Thin convenience layer over cex_crew.py. Reads a target artifact,
picks a scoring rubric, invokes the cross_provider_council crew,
parses output, computes divergence, prints consensus + dissent.

Usage:
    python _tools/cex_council.py --artifact path.md [--rubric path.md] \
        [--providers claude,gemini,ollama] [--auto]

--auto mode: read artifact frontmatter. If requires_council: true OR
within-model score >= 9.5, invoke council. Else exit 0 silently.
"""

import argparse
import json
import math
import os
import subprocess
import sys
import tempfile
import re

CREW_NAME = "cross_provider_council"
DEFAULT_PROVIDERS = ["claude", "gemini", "ollama"]
SYCOPHANCY_THRESHOLD = 9.5
DIVERGENCE_THRESHOLD = 0.3


def parse_frontmatter(path):
    """Extract YAML frontmatter from a markdown file (simple parser)."""
    fm = {}
    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    if not lines or lines[0].strip() != "---":
        return fm
    end = -1
    for i, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            end = i
            break
    if end < 0:
        return fm
    for line in lines[1:end]:
        if ":" in line:
            key, _, val = line.partition(":")
            fm[key.strip()] = val.strip()
    return fm


def should_invoke(artifact_path):
    """Check auto-invoke conditions from artifact frontmatter."""
    fm = parse_frontmatter(artifact_path)
    if fm.get("requires_council", "").lower() == "true":
        return True
    quality = fm.get("quality", "null")
    if quality != "null":
        try:
            if float(quality) >= SYCOPHANCY_THRESHOLD:
                return True
        except ValueError:
            pass
    return False


def write_charter(artifact_path, rubric_path, providers):
    """Generate a temporary team_charter for this council invocation."""
    charter = {
        "crew": CREW_NAME,
        "artifact": os.path.abspath(artifact_path),
        "rubric": os.path.abspath(rubric_path) if rubric_path else None,
        "providers": providers,
        "divergence_threshold": DIVERGENCE_THRESHOLD,
    }
    fd, path = tempfile.mkstemp(suffix=".json", prefix="council_charter_")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(charter, f, indent=2)
    return path


def compute_consensus(scores):
    """Return (mean, stddev) for a list of numeric scores."""
    n = len(scores)
    if n == 0:
        return 0.0, 0.0
    mean = sum(scores) / n
    variance = sum((s - mean) ** 2 for s in scores) / n
    return round(mean, 2), round(math.sqrt(variance), 2)


def run_council(artifact_path, rubric_path, providers):
    """Invoke the cross_provider_council crew via cex_crew.py."""
    charter_path = write_charter(artifact_path, rubric_path, providers)
    crew_script = os.path.join(os.path.dirname(__file__), "cex_crew.py")

    cmd = [
        sys.executable, crew_script, "run", CREW_NAME,
        "--charter", charter_path,
        "--execute",
    ]

    print(f"[council] invoking {CREW_NAME} with {len(providers)} providers")
    print(f"[council] artifact: {artifact_path}")
    print(f"[council] rubric: {rubric_path or '(default)'}")
    print(f"[council] providers: {', '.join(providers)}")
    print()

    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        print(f"[council] crew exited with code {result.returncode}")
        if result.stderr:
            print(f"[council] stderr: {result.stderr[:500]}")
        return None

    return result.stdout


def parse_crew_output(output):
    """Parse crew output for per-judge scores and rationales.

    Expected format per judge line:
        JUDGE:<provider>:SCORE:<float>:RATIONALE:<text>
    """
    judges = []
    if not output:
        return judges
    pattern = re.compile(
        r"JUDGE:(\w+):SCORE:([\d.]+):RATIONALE:(.*)", re.IGNORECASE
    )
    for line in output.splitlines():
        m = pattern.search(line)
        if m:
            judges.append({
                "provider": m.group(1),
                "score": float(m.group(2)),
                "rationale": m.group(3).strip(),
            })
    return judges


def print_verdict(judges, threshold):
    """Print consensus verdict with dissent analysis."""
    if not judges:
        print("[council] no judge output parsed -- crew may need manual review")
        return 1

    scores = [j["score"] for j in judges]
    consensus, divergence = compute_consensus(scores)

    print("=" * 60)
    print("CROSS-PROVIDER COUNCIL VERDICT")
    print("=" * 60)
    print()

    for j in judges:
        marker = " *DISSENT*" if abs(j["score"] - consensus) > threshold else ""
        print(f"  {j['provider']:>8}: {j['score']:.1f}/10{marker}")
        print(f"           {j['rationale'][:120]}")
        print()

    decision = "PASS" if divergence <= threshold else "FAIL"
    dissent_count = sum(
        1 for j in judges if abs(j["score"] - consensus) > threshold
    )

    print(f"  consensus={consensus} divergence={divergence} "
          f"dissent_count={dissent_count} -- {decision}")
    print()

    if decision == "FAIL":
        print("[council] BLOCKED: divergence exceeds threshold "
              f"({divergence} > {threshold})")
        print("[council] review dissent rationales before publication")
        return 1

    print(f"[council] PASSED: consensus {consensus}/10")
    return 0


def main():
    parser = argparse.ArgumentParser(
        description="Cross-provider judging council"
    )
    parser.add_argument("--artifact", required=True, help="Path to artifact")
    parser.add_argument("--rubric", default=None, help="Path to scoring rubric")
    parser.add_argument(
        "--providers",
        default=",".join(DEFAULT_PROVIDERS),
        help="Comma-separated provider list (default: claude,gemini,ollama)",
    )
    parser.add_argument(
        "--auto",
        action="store_true",
        help="Auto-invoke only if frontmatter requires_council or score >= 9.5",
    )
    args = parser.parse_args()

    if not os.path.isfile(args.artifact):
        print(f"[council] artifact not found: {args.artifact}")
        sys.exit(1)

    if args.auto and not should_invoke(args.artifact):
        sys.exit(0)

    providers = [p.strip() for p in args.providers.split(",") if p.strip()]

    output = run_council(args.artifact, args.rubric, providers)
    judges = parse_crew_output(output)
    rc = print_verdict(judges, DIVERGENCE_THRESHOLD)
    sys.exit(rc)


if __name__ == "__main__":
    try:
        from cex_agent_io import wrap_main

        def _main_wrapper(argv):
            sys.argv = [sys.argv[0]] + argv
            main()
            return 0

        sys.exit(wrap_main(_main_wrapper, sys.argv[1:], label="cex_council"))
    except ImportError:
        main()
