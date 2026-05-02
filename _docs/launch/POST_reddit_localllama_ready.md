**[Show] CEXAI -- typed AI knowledge system for local + cloud LLMs. Open source.**

Hey r/LocalLLaMA -- Intelligence compounds when exchanged.

Tired of every project starting from scratch. Best prompts locked in chat. Workflows in my head. Knowledge dying in DMs. So I built CEXAI.

**Thesis**: AI agents need a typed substrate, not another framework. Every artifact has a kind, pillar, quality score, and 8-Function Pipeline trace. Same 301 kinds whether you run Claude, Codex, Gemini, or local Ollama.

**Why it might matter**:
- Native Ollama (qwen3, llama3.1, gemma2). No API key for the free tier.
- Switch providers in one YAML. Mid-grid fallback chains. Quota-aware routing.
- Pre-flight context compression (~70% token reduction) before nucleus boot.
- Fine-tuned `cex-student` (gemma2:9b QLoRA) ships as the local secretariat tier.

**Numbers**: 302 builders, 156 CLI tools, 7 nuclei (each a full AI department: sin lens, MCP toolbox, sub-agents, memory, quality gates), 4 runtimes.

**Tradeoff**: ~15K boot tokens per session. Worth it for the pipeline.

Repo: https://github.com/GatoaoCubo/cex -- MIT. Happy to answer routing or taxonomy questions.
