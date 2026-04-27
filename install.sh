#!/usr/bin/env bash
# CEX -- One-Click Installer for macOS / Linux / WSL / Git-Bash
#
# Cross-platform mirror of install.cmd. Detects OS, installs deps,
# runs cex_bootstrap.py for first-time brand setup.
#
# Usage:
#   bash install.sh          # interactive, prompts before each step
#   bash install.sh --yes    # non-interactive, accept all defaults

set -euo pipefail

YES=false
for arg in "$@"; do
  case "$arg" in
    --yes|-y) YES=true ;;
    --help|-h)
      echo "Usage: bash install.sh [--yes]"
      echo "  --yes  non-interactive (accept all defaults)"
      exit 0
      ;;
  esac
done

confirm() {
  if [ "$YES" = true ]; then return 0; fi
  read -rp "$1 [y/N] " ans
  [[ "$ans" =~ ^[Yy] ]]
}

step() { echo ""; echo "  [$1/$TOTAL_STEPS] $2"; }
ok() { echo "  [OK] $1"; }
fail() { echo "  [FAIL] $1"; exit 1; }

TOTAL_STEPS=6

echo "========================================"
echo " CEX -- One-Click Installer (Unix-like)"
echo "========================================"
echo ""
echo "This will check + install: Python 3.10+, Git, dependencies."
echo "Then run brand bootstrap (~2 min interactive setup)."
echo ""
if ! confirm "Continue?"; then exit 0; fi

# --- 1. OS detection ---
step 1 "Detecting OS..."
case "$(uname -s)" in
  Darwin)  OS=macos ;;
  Linux)   OS=linux ;;
  CYGWIN*|MINGW*|MSYS*) OS=windows-bash ;;
  *) fail "Unsupported OS: $(uname -s)" ;;
esac
ok "OS: $OS"

# --- 2. Git ---
step 2 "Checking Git..."
if command -v git >/dev/null; then
  ok "Git: $(git --version)"
else
  if [ "$OS" = "macos" ]; then
    echo "  [INSTALLING] xcode-select --install (will prompt)"
    xcode-select --install || true
  elif [ "$OS" = "linux" ]; then
    if command -v apt-get >/dev/null; then sudo apt-get install -y git; fi
    if command -v dnf >/dev/null; then sudo dnf install -y git; fi
    if command -v pacman >/dev/null; then sudo pacman -S --noconfirm git; fi
  else
    fail "Git not installed. Install Git for Windows: https://git-scm.com/"
  fi
fi

# --- 3. Python 3.10+ ---
step 3 "Checking Python 3.10+..."
PY=""
for cmd in python3.12 python3.11 python3.10 python3 python; do
  if command -v "$cmd" >/dev/null; then
    VER=$("$cmd" -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")' 2>/dev/null || echo "0.0")
    MAJOR=${VER%%.*}
    MINOR=${VER#*.}
    if [ "$MAJOR" = "3" ] && [ "${MINOR}" -ge 10 ]; then
      PY="$cmd"
      break
    fi
  fi
done
if [ -z "$PY" ]; then
  if [ "$OS" = "macos" ]; then
    if command -v brew >/dev/null; then brew install python@3.12; PY=python3.12; fi
  elif [ "$OS" = "linux" ]; then
    if command -v apt-get >/dev/null; then sudo apt-get install -y python3 python3-pip python3-venv; PY=python3; fi
  fi
fi
if [ -z "$PY" ]; then fail "Python 3.10+ not found. Install: https://www.python.org/"; fi
ok "Python: $($PY --version)"

# --- 4. Pip + dependencies ---
step 4 "Installing CEX dependencies (requirements.txt)..."
"$PY" -m pip install --upgrade pip --quiet
"$PY" -m pip install -r requirements.txt
ok "Core dependencies installed"

if confirm "Install LLM provider clients (anthropic/openai/google-genai)?"; then
  "$PY" -m pip install -r requirements-llm.txt
  ok "LLM clients installed"
fi

# --- 5. Doctor check ---
step 5 "Running cex_doctor..."
"$PY" _tools/cex_doctor.py | tail -5

# --- 6. Brand bootstrap ---
step 6 "Brand bootstrap..."
if [ -f .cex/brand/brand_config.yaml ]; then
  ok "Brand already configured (skip --reset to reconfigure)"
else
  if confirm "Configure brand identity now? (~2 min, ~6 questions)"; then
    "$PY" _tools/cex_bootstrap.py
  else
    echo "  [SKIP] Run 'python _tools/cex_bootstrap.py' later to configure brand"
  fi
fi

echo ""
echo "========================================"
echo " CEX installation complete."
echo "========================================"
echo ""
echo "Next steps:"
echo "  1. Set API keys in .env (cp .env.example .env, then edit)"
echo "  2. Try: python _tools/cex_8f_runner.py 'create knowledge card about X' --kind knowledge_card --dry-run"
echo "  3. Read: QUICKSTART.md"
echo "  4. Multi-runtime: dispatch.sh works on Mac/Linux/WSL/Git-Bash"
echo ""
