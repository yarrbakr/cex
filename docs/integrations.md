---
id: integrations
kind: api_reference
pillar: P04
nucleus: N01
title: "CEXAI Integrations Catalog"
version: 1.0.0
created: "2026-05-02"
updated: "2026-05-02"
author: n01_intelligence
sin_lens: analytical_envy
quality: null
density_score: null
tags: [integrations, ecosystem, catalog, llm-providers, rag, tools, mcp]
tldr: "Index of every LLM provider, runtime CLI, RAG primitive, tool, memory backend, and observability hook CEXAI composes. Every row cites a real file."
---

# CEXAI Integrations Catalog

> CEXAI composes N+ tools — pick what you have wired. Layout cue: LlamaHub
> (https://llamahub.ai/). Every row points to a real file in this repo.
> "kind: X" means an LLM can build any number via
> `bash _spawn/dispatch.sh solo n03 "create X for ..."`.

## LLM Providers — kind `model_provider`, P02

Builder: `archetypes/builders/model-provider-builder/` (12 ISOs).

| Provider | Reference |
|---|---|
| Anthropic Claude | `N00_genesis/P02_model/examples/ex_model_provider_anthropic_claude.md` |
| OpenAI / GPT-5 | `archetypes/builders/model-provider-builder/bld_model_model_provider.md` (boundary) |
| Google Gemini | `N00_genesis/P02_model/examples/ex_model_card_google_gemini_2_5_pro.md` |
| Ollama (local) | `.cex/config/nucleus_models.yaml` (fallback_chain entries) |
| Groq (Whisper) | `N00_genesis/P04_tools/examples/ex_api_client_groq_whisper.md` |
| Mistral | declared in `bld_model_model_provider.md` boundary |
| Together AI | declared in `bld_model_model_provider.md` boundary |
| LiteLLM proxy | `boot/litellm_proxy.ps1` + `.cex/P09_config/litellm_config.yaml` |

## Runtimes / CLIs

Boot scripts in `boot/` read per-nucleus model from `.cex/config/nucleus_models.yaml`.

| Runtime | Boot script | Status |
|---|---|---|
| Claude Code | `boot/n0X.ps1` | primary, `tier: full_8f` (Opus / Sonnet / Haiku 4.5) |
| OpenAI Codex | `boot/n0X_codex.ps1` | supported; N07 verifies + commits (no auto-git) |
| Google Gemini | `boot/n0X_gemini.ps1` | supported; flash-lite Mode B works, Mode A weak |
| Ollama (local) | `boot/n0X_ollama.ps1` | F6-only; full 8F via `cex_decompose.py` |
| LiteLLM proxy | `boot/n0X_litellm.ps1` + `boot/litellm_proxy.ps1` | unified OpenAI-compatible front |

## RAG building blocks

Builders at `archetypes/builders/<kind>-builder/`.

| Kind | Pillar | Example |
|---|---|---|
| `rag_source` | P01 | `N00_genesis/P01_knowledge/examples/ex_rag_source_brain_faiss_index.md` |
| `chunk_strategy` | P01 | `N00_genesis/P01_knowledge/examples/ex_chunk_strategy_recursive_1000.md` |
| `embedder_provider` | P01 | `N00_genesis/P01_knowledge/examples/ex_embedder_provider_openai_ada.md` |
| `embedding_config` | P01 | `N00_genesis/P01_knowledge/examples/ex_embedding_config_nomic_embed_text.md` |
| `vector_store` | P01 | `N00_genesis/P01_knowledge/examples/ex_vector_store_pinecone.md` |
| `retriever` | P04 | `N00_genesis/P04_tools/examples/ex_retriever_pinecone.md` |
| `retriever_config` | P01 | `N00_genesis/P01_knowledge/examples/ex_retriever_config_hybrid_rag.md` |
| `reranker_config` | P01 | `archetypes/builders/reranker-config-builder/` |
| `agentic_rag` | P01 | `N00_genesis/P01_knowledge/kind_agentic_rag/kind_manifest_n00.md` |
| `graph_rag_config` | P01 | `N00_genesis/P01_knowledge/kind_graph_rag_config/kind_manifest_n00.md` |
| `document_loader` | P04 | `N00_genesis/P04_tools/examples/ex_document_loader_pdf.md` |

Preflight: `_tools/cex_preflight.py` (local TF-IDF) + `nucleus_models.yaml > preflight.cloud` (Haiku rerank).

## Tools (P04)

| Kind | Example |
|---|---|
| `search_tool` | `N00_genesis/P04_tools/examples/ex_search_tool_tavily.md` (Tavily) |
| `browser_tool` | `N00_genesis/P04_tools/examples/ex_browser_tool_playwright.md` |
| `mcp_server` | `N00_genesis/P04_tools/examples/ex_mcp_server_codexa_brain.md` |
| `code_executor` | `N00_genesis/P04_tools/examples/ex_code_executor_python_sandbox.md` |
| `vision_tool` | `archetypes/builders/vision-tool-builder/` |
| `audio_tool` | `N00_genesis/P04_tools/examples/ex_audio_tool_whisper.md` |
| `computer_use` | `N00_genesis/P04_tools/examples/ex_computer_use_desktop_agent.md` |
| `cli_tool` | `N00_genesis/P04_tools/examples/ex_cli_tool_cex_doctor.md` (+ 14 more) |
| `api_client` | `N00_genesis/P04_tools/examples/ex_api_client_groq_whisper.md` |
| `webhook` / `notifier` / `messaging_gateway` | `archetypes/builders/{webhook,notifier,messaging-gateway}-builder/` |
| `toolkit` | `archetypes/builders/toolkit-builder/` (bundles N tools into one allowlist) |
| `mcp_app_extension` | `archetypes/builders/mcp-app-extension-builder/` |

### MCP servers shipped in `.mcp.json`

| Server | Package | Default | Activates |
|---|---|---|---|
| github | `@modelcontextprotocol/server-github` | enabled | `GITHUB_PAT` (read-only by N07 policy) |
| fetch | `mcp-server-fetch` (uvx) | enabled | none |
| markitdown | `markitdown-mcp-npx` | enabled | none |
| firecrawl | `firecrawl-mcp` | opt-in | `FIRECRAWL_API_KEY` |
| notebooklm | `notebooklm-mcp@latest` | disabled | `boot/chrome_cdp.ps1` |
| postgres | `@modelcontextprotocol/server-postgres` | disabled | connection string |
| canva | `@mcp_factory/canva-mcp-server` | disabled | `CANVA_CLIENT_ID` + secret |
| playwright | `@playwright/mcp` | disabled | Chrome CDP at `:9222` |

Per-nucleus overlays `.mcp-n0X.json` are gitignored.

## Memory backends (P10)

| Kind | Reference |
|---|---|
| `session_backend` | `N00_genesis/P10_memory/examples/ex_session_backend_redis_config.md` |
| `session_state` | `N00_genesis/P10_memory/examples/ex_session_state_supervisor_dispatch.md` |
| `entity_memory` | `N00_genesis/P10_memory/examples/ex_entity_memory_user_preferences.md` |
| `episodic_memory` | `archetypes/builders/episodic-memory-builder/` |
| `procedural_memory` | `archetypes/builders/procedural-memory-builder/` |
| `working_memory` | `archetypes/builders/working-memory-builder/` |
| `prospective_memory` | `archetypes/builders/prospective-memory-builder/` |
| `knowledge_index` | `N01_intelligence/P10_memory/knowledge_index_intelligence.md` |
| `memory_architecture` | `archetypes/builders/memory-architecture-builder/` |
| `memory_summary` | `N00_genesis/P10_memory/examples/ex_memory_summary_conversation_compress.md` |
| `compression_config` | `N00_genesis/P10_memory/examples/ex_compression_config_token_reduction_50pct.md` |
| `prompt_cache` | `archetypes/builders/prompt-cache-builder/` |

DB wiring (kind `db_connector`): `N00_genesis/P04_tools/examples/ex_db_connector_postgres.md`,
`N00_genesis/P09_config/ex_db_connector_supabase.md`.

## Observability

| Kind | Reference |
|---|---|
| `trace_config` | `N00_genesis/P07_evals/examples/ex_trace_config_opentelemetry.md` |
| `audit_log` | `N00_genesis/P11_feedback/kind_audit_log/kind_manifest_n00.md` |
| `llm_judge` | `N00_genesis/P07_evals/examples/ex_llm_judge_answer_relevance.md` |
| `judge_config` | `archetypes/builders/judge-config-builder/` |
| `bias_audit` | `archetypes/builders/bias-audit-builder/` |
| `reasoning_trace` | `archetypes/builders/reasoning-trace-builder/` |
| `benchmark` / `benchmark_suite` | `archetypes/builders/benchmark{,-suite}-builder/` |
| `regression_check` | `archetypes/builders/regression-check-builder/` |
| `quality_gate` | `N00_genesis/P11_feedback/examples/ex_quality_gate_cex_quality.md` |

Cross-provider COUNCIL (F7c, `.claude/rules/8f-reasoning.md`) composes multiple `llm_judge` instances and surfaces divergence.

## How to add a new integration

```bash
python _tools/cex_intent_resolver.py "wire Cohere reranker"
# -> kind: reranker_config, pillar: P01, nucleus: N04
bash _spawn/dispatch.sh solo n03 "create reranker_config for Cohere rerank-3"
python _tools/cex_doctor.py && python _tools/cex_compile.py
```

No kind matches? Run the 5-question test in `.claude/rules/composable-crew.md`
first — taxonomy gaps are usually composition gaps. Genuinely new verticals:
`_tools/cex_new_nucleus.py`. Registry: `.cex/kinds_meta.json` (301 kinds).
Subagents: `.claude/agents/<kind>-builder.md` (302 files).

## Related Artifacts

| Artifact | Relationship | Score |
|---|---|---|
| [[p05_cg_cex]] | upstream — landing points here | 0.30 |
| [[p01_faq_cex_common_questions]] | related — FAQ link target | 0.28 |
| [[spec_cex_architecture_review]] | upstream — architecture context | 0.26 |
| [[kc_pillar_brief_p04_tools_en]] | related — P04 narrative | 0.25 |
| [[kind-builder]] | downstream — extend any kind | 0.24 |
| [[bld_tools_kind]] | related — tool-builder ISO contract | 0.23 |
| [[vocabulary_cex_rosetta]] | related — term canonicalization | 0.22 |
