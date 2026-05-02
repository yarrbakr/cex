#!/usr/bin/env bash
# CEXAI README hero -- 60-second asciinema demo script.
#
# Run inside an asciinema recording on an 80x24 terminal:
#   asciinema rec _docs/launch/demo.cast
#   bash _docs/launch/demo_60s.sh
#   <Ctrl-D>
#
# Budget (cumulative seconds at end of each segment):
#   05s  banner + README head
#   15s  cex_doctor health check
#   30s  dispatch status + n07 self-audit
#   50s  live 8F dry-run
#   60s  recent git log
#
# Keep all output <= 80 cols. No personal paths. No real env vars.

set -e

# Slow type helper so commands look human-paced (not instant paste).
type_cmd() {
  printf '$ '
  for ((i=0; i<${#1}; i++)); do
    printf '%s' "${1:$i:1}"
    sleep 0.02
  done
  printf '\n'
  sleep 0.4
}

# ---------- 0..5s : banner ----------
clear
echo "================================================================"
echo "  CEXAI -- Cognitive Exchange AI                                "
echo "  301 kinds . 12 pillars . 8 nuclei . 8F pipeline               "
echo "================================================================"
sleep 1.5
type_cmd "head -12 README.md"
head -12 README.md
sleep 1.5

# ---------- 5..15s : doctor (proves repo is healthy) ----------
clear
echo "# 1/4  Repo health -- cex_doctor.py"
sleep 0.8
type_cmd "python _tools/cex_doctor.py | tail -3"
python _tools/cex_doctor.py 2>/dev/null | tail -3
sleep 1.5

# ---------- 15..30s : dispatch + self-audit ----------
clear
echo "# 2/4  Orchestrator state -- dispatch + N07 self-audit"
sleep 0.8
type_cmd "bash _spawn/dispatch.sh status"
bash _spawn/dispatch.sh status 2>/dev/null || echo "(no active grid)"
sleep 1.0
type_cmd "python _tools/cex_n07_self_audit.py | tail -3"
python _tools/cex_n07_self_audit.py 2>/dev/null | tail -3
sleep 1.5

# ---------- 30..50s : live build (dry-run) ----------
clear
echo "# 3/4  Live 8F pipeline -- 'create glossary entry for agent'"
sleep 0.8
type_cmd "python _tools/cex_8f_runner.py \"glossary: agent\" --dry-run"
python _tools/cex_8f_runner.py "glossary: agent" --dry-run 2>/dev/null \
  | sed 's|.*/cex/||g' \
  | head -25
sleep 2.0

# ---------- 50..60s : recent activity ----------
clear
echo "# 4/4  Proof of life -- recent commits"
sleep 0.8
type_cmd "git log --oneline -5"
git log --oneline -5
sleep 1.0

echo
echo "================================================================"
echo "  github.com/GatoaoCubo/cex   --   MIT"
echo "================================================================"
sleep 2.0
