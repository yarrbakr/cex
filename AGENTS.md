# CEX -- Codex CLI Runtime Entry

Codex CLI runtime entry for CEXAI. See `CLAUDE.md` for full system overview.

**Codex-specific**: Codex does NOT support `--append-system-prompt`. Boot scripts inline the system prompt via `$sysPrompt` variable in `boot/n0X_codex.ps1`.

## Read Order

1. `CLAUDE.md` (root -- positioning, sins, rules, pointers)
2. `.claude/rules/n0{X}-{role}.md` (your nucleus identity + 8F rules)
3. `.cex/runtime/handoffs/n0{X}_task_codex.md` (current task)
