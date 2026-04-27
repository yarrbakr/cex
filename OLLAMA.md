# CEX -- Ollama / LiteLLM Runtime Entry

Ollama / LiteLLM runtime entry for CEXAI. See `CLAUDE.md` for full system overview.

**Ollama-specific**: Models routed via `boot/litellm_proxy.ps1` + per-nucleus `boot/n0X_ollama.ps1`. Free local fallback when API keys are absent. Configure models in `.cex/config/nucleus_models.yaml`.

## Read Order

1. `CLAUDE.md` (root -- positioning, sins, rules, pointers)
2. `.claude/rules/n0{X}-{role}.md` (your nucleus identity + 8F rules)
3. `.cex/runtime/handoffs/n0{X}_task_ollama.md` (current task)
