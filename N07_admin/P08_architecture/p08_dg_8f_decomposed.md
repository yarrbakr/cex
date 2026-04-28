---
id: p08_dg_8f_decomposed
kind: diagram
pillar: P08
version: "1.0.0"
created: "2026-04-28"
updated: "2026-04-28"
author: n07
domain: orchestration
quality: null
tags: [8f, decomposition, multi-model, pipeline, architecture]
tldr: "8F pipeline decomposed into 3 stages routed across model tiers: THINK(F1-F4) on Opus/Sonnet, GENERATE(F6) on any model, VALIDATE(F7-F8) via tool council."
scope: "8F pipeline stage decomposition and model-tier routing for CEX multi-runtime dispatch"
notation: mermaid
zoom_level: system
components: [THINK, GENERATE, VALIDATE, prompt_package, raw_artifact, scored_artifact, tool_council, fallback_path]
connections: [user_intent->THINK, THINK->prompt_package, prompt_package->GENERATE, GENERATE->raw_artifact, raw_artifact->VALIDATE, VALIDATE->scored_artifact]
layers: [intent, reasoning, generation, validation, output]
annotations: ["full_8f tier bypasses decomposition and runs F1-F8 end-to-end", "VALIDATE is zero-token: cex_doctor + cex_score + cex_compile are pure tools", "GENERATE accepts any model that can fill a structured template"]
keywords: [8f, decompose, model-tier, prompt-package, tool-council, fallback, haiku, opus, sonnet]
related:
  - bld_tools_data_contract
  - bld_collaboration_agent_package
  - bld_tools_bounded_context
  - bld_tools_value_object
  - p10_lr_e2e_eval_builder
  - bld_tools_deployment_manifest
  - bld_tools_domain_event
  - p01_kc_8f_pipeline
  - agent_card_engineering_nucleus
  - bld_tools_domain_vocabulary
---

## Scope

8F pipeline (F1-F8) decomposed into 3 model-tier stages. Shows how user intent flows through reasoning, generation, and validation layers, with model assignments per stage and the fallback path for full_8f-capable models running end-to-end.

## Diagram

```mermaid
flowchart TD
    U([user intent]) --> R{model tier?}

    R -- full_8f --> FB[F1 CONSTRAIN\nF2 BECOME\nF3 INJECT\nF4 REASON\nF6 PRODUCE\nF7 GOVERN\nF8 COLLABORATE]
    FB --> SA2([scored artifact])

    R -- decomposed --> S1

    subgraph S1["STAGE 1 -- THINK  (Opus / Sonnet)"]
        F1[F1 CONSTRAIN\nkind + pillar + schema]
        F2[F2 BECOME\nbuilder ISOs loaded]
        F3[F3 INJECT\nKC + examples + memory]
        F4[F4 REASON\nplan + approach]
        F1 --> F2 --> F3 --> F4
    end

    F4 --> PP([prompt package\n.md structured])

    subgraph S2["STAGE 2 -- GENERATE  (Haiku / Flash / Ollama-FT)"]
        F6[F6 PRODUCE\nfill template from package]
    end

    PP --> F6
    F6 --> RA([raw artifact\n.md frontmatter + body])

    subgraph S3["STAGE 3 -- VALIDATE  (tool council, 0 tokens)"]
        J1[cex_doctor\nstructure + density + wiring]
        J2[cex_score\nL1 structural checks]
        J3[cex_compile\nYAML + wikilinks + schema]
        J1 & J2 & J3 --> VD{all pass?}
        VD -- yes --> F8[F8 COLLABORATE\ngit commit + signal]
        VD -- no --> F6
    end

    RA --> J1
    RA --> J2
    RA --> J3
    F8 --> SA([scored artifact\nstructural_score + commit])
```

## Legend

| Shape / Style | Meaning |
|---------------|---------|
| `([...])` oval | Data artifact in flight |
| `[...]` rectangle | Pipeline function or tool |
| `{...}` diamond | Routing decision |
| `subgraph` box | Stage boundary with model tier label |
| solid arrow `-->` | Data or control flow |
| `--label-->` | Conditional route with label |
| `J1 & J2 & J3` | Parallel execution (all 3 judges run) |

## Components

| Component | Role | Layer |
|-----------|------|-------|
| user intent | Entry point -- raw intent string | intent |
| THINK (F1-F4) | Reasoning: resolve kind, load ISOs, inject context, plan | reasoning |
| prompt package | Structured .md handoff: identity + context + plan + template | reasoning |
| GENERATE (F6) | Fill template from prompt package | generation |
| raw artifact | .md with frontmatter + body, not yet validated | generation |
| VALIDATE (F7-F8) | Tool council: doctor + score + compile; retry loop | validation |
| scored artifact | .md + structural_score + git commit + signal | output |
| fallback (full_8f) | Opus/Sonnet running F1-F8 end-to-end (current behavior) | reasoning |

## Connections

| From | To | Type | Data |
|------|----|------|------|
| user intent | model tier router | dispatch | intent string |
| THINK (F4) | prompt package | produce | structured .md |
| prompt package | GENERATE (F6) | inject | identity + context + template |
| GENERATE (F6) | raw artifact | produce | .md frontmatter + body |
| raw artifact | tool council | validate | .md file path |
| tool council (pass) | F8 COLLABORATE | gate | structural_score |
| tool council (fail) | F6 PRODUCE | retry | failure details |
| F8 COLLABORATE | scored artifact | output | commit hash + signal |

## Annotations

- **Decomposed path** requires prompt package as the Stage 1 output contract. The interface is defined in `[[p06_if_prompt_package]]`.
- **full_8f fallback** is the current default for all grid/solo dispatch. Decomposition is opt-in via tier config in `nucleus_models.yaml`.
- **VALIDATE is zero-token** -- cex_doctor, cex_score, cex_compile are deterministic tools. No LLM call in Stage 3 unless cross-nucleus review is enabled.
- **Retry loop** (VALIDATE -> F6): max 2 retries per spec. After 2 fails, artifact is flagged BLOCKED and surfaced to human review.
- **local_f6 tier** (Ollama fine-tuned) targets Stage 2 after MISSION_OLLAMA_F6_FINETUNE completes. Currently DEFERRED.

## References

1. [[spec_8f_decompose]] -- parent decision record with stress-test evidence and tier definitions
2. [[8f-reasoning]] -- the full 8F pipeline this diagram decomposes
3. [[p06_if_prompt_package]] -- Stage 1 output contract (interface kind)
4. [[p12_pt_8f_decomposed]] -- pipeline_template wiring the 3 stages


## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_tools_data_contract]] | upstream | 0.23 |
| [[bld_collaboration_agent_package]] | downstream | 0.23 |
| [[bld_tools_bounded_context]] | related | 0.22 |
| [[bld_tools_value_object]] | upstream | 0.22 |
| [[p10_lr_e2e_eval_builder]] | downstream | 0.22 |
| [[bld_tools_deployment_manifest]] | downstream | 0.21 |
| [[bld_tools_domain_event]] | downstream | 0.21 |
| [[p01_kc_8f_pipeline]] | upstream | 0.21 |
| [[agent_card_engineering_nucleus]] | upstream | 0.21 |
| [[bld_tools_domain_vocabulary]] | upstream | 0.21 |
