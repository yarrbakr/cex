#!/bin/bash
# CEX Release to Public -- bash wrapper for cex_release.py
#
# Closes PODCAST_OSS_V2 W3 (DP7): pushes lab -> public with pre-flight,
# stable-tag filtering, and GitHub release creation.
#
# Usage:
#   bash _spawn/release_to_public.sh                # Real push (after dry-run!)
#   bash _spawn/release_to_public.sh --dry-run      # Preview actions
#   bash _spawn/release_to_public.sh --tags-only    # Push only stable tags
#   bash _spawn/release_to_public.sh --no-gh        # Skip GitHub release creation
#
# Exit codes:
#   0 = success
#   1 = pre-flight failed or push error
#
# This script is intentionally thin -- all logic lives in _tools/cex_release.py
# so it stays cross-platform (Windows users invoke the Python directly).

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

PY="${PYTHON:-python}"
if ! command -v "$PY" >/dev/null 2>&1; then
    echo "[release] FAIL: python not found in PATH (set PYTHON env var or install)" >&2
    exit 1
fi

if [ ! -f "_tools/cex_release.py" ]; then
    echo "[release] FAIL: _tools/cex_release.py not found" >&2
    exit 1
fi

echo "[release] Invoking cex_release.py (root=$REPO_ROOT)"
exec "$PY" _tools/cex_release.py "$@"
