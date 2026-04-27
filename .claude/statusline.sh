#!/bin/bash
# CEX status line -- shows model + tier + repo + branch + changes + context %
input=$(cat)
MODEL=$(echo "$input" | jq -r '.model.display_name // "?"')
PCT=$(echo "$input" | jq -r '.context_window.used_percentage // 0' | cut -d. -f1)
TIER="${CEX_TIER:-dev}"
TIER=$(echo "$TIER" | tr '[:lower:]' '[:upper:]')
if [ -d .git ]; then
  BRANCH=$(git rev-parse --abbrev-ref HEAD 2>/dev/null)
  REM_NAME="${CEX_REMOTE:-origin}"
  REMOTE=$(git config --get "remote.$REM_NAME.url" 2>/dev/null | sed 's/.*\///' | sed 's/\.git$//')
  CHANGES=$(git status --porcelain 2>/dev/null | wc -l | tr -d ' ')
  printf "[%s | %s | %s%%] %s@%s (%s)" "$TIER" "$MODEL" "$PCT" "$REMOTE" "$BRANCH" "$CHANGES"
else
  printf "[%s | %s | %s%%] no-repo" "$TIER" "$MODEL" "$PCT"
fi
