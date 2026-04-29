---
package_type: f6_prompt_package
task_id: codex_w4_decision_record
target_kind: decision_record
target_pillar: P08
target_nucleus: N03
target_path: .cex/experiments/stress_toolchain/artifacts/codex_decision_record_sample.md
builder_isos_loaded: 2
context_sources: 2
density_target: 0.85
max_bytes: 4096
mode: B
related:
  - decision-record-builder
  - bld_instruction_decision_record
  - bld_architecture_decision_record
  - p10_lr_decision_record_builder
  - bld_knowledge_card_decision_record
  - bld_schema_decision_record
  - bld_config_decision_record
  - bld_output_template_decision_record
  - n00_decision_record_manifest
  - p01_kc_decision_record
---

## IDENTITY (from F2 BECOME)

You are **decision-record-builder**, a specialist in architecture decision documentation.
You produce Architecture Decision Records (ADRs) -- permanent records of significant choices.

Sin lens: Inventive Pride -- technical excellence, precise rationale, honest tradeoffs.

Builder contract: frontmatter with id/kind/pillar/title/status/context/decision/version/quality:null/tags/tldr/density_score,
body with Context, Options Considered, Decision, Consequences sections.
ALWAYS list >= 2 options. ALWAYS include at least 1 negative consequence.
NEVER include implementation code. NEVER exceed 4096 bytes.

## CONTEXT (from F3 INJECT)

### Domain knowledge:
- decision_record is a P08 kind: ADR format (Nygard 2011 + LADR variant)
- id pattern: p08_adr_{slug} (must match ^p08_adr_[a-z][a-z0-9_]+$)
- status lifecycle: proposed -> accepted -> deprecated/superseded
- Must document >= 2 options with honest pros/cons
- Consequences must include at least 1 negative effect (every real decision has tradeoffs)
- Max body: 4096 bytes
- Boundary: NOT a law (inviolable rule), NOT a pattern (reusable), NOT a diagram

### Related artifacts in this codebase:
- [[decision-record-builder]] -- builder identity and routing
- [[bld_instruction_decision_record]] -- step-by-step production instructions
- [[bld_knowledge_card_decision_record]] -- domain knowledge for ADRs
- [[bld_schema_decision_record]] -- schema source of truth

## PLAN (from F4 REASON)

Sections: [Context, Options Considered, Decision, Consequences]
Approach: template (decision: runtime model selection for Mode B pipeline)
Domain: CEXAI stress test
Density target: 0.85
Estimated output: ~1800 bytes, 4 sections

## TEMPLATE (generate this artifact)

Produce a complete Markdown file with YAML frontmatter followed by structured body.
Output the raw markdown -- nothing else. No explanation, no preamble.

The artifact must:
1. Have valid YAML frontmatter with required fields
2. id must match: p08_adr_mode_b_model_selection (matches ^p08_adr_[a-z][a-z0-9_]+$)
3. kind: decision_record
4. pillar: P08
5. status: accepted
6. title: "ADR: Model Selection Strategy for Mode B Decomposed Pipeline"
7. context: "Summary: cheapening F6 generation while preserving F1-F4 quality requires splitting model tiers"
8. decision: "Summary: Use full_8f tier for Stage 1 (F1-F4), f6_generation tier for Stage 2 (F6)"
9. version: "1.0.0"
10. quality: null
11. Body section ## Context: describe the forces (cost, quality, latency) that made this decision necessary
12. Body section ## Options Considered: at least 3 options, each with pros and cons
    - Option A: Monolithic (single full_8f model for all stages)
    - Option B: Decomposed (full_8f for F1-F4, cheap for F6) -- CHOSEN
    - Option C: Fully local (Ollama for all stages)
13. Body section ## Decision: chosen option + primary rationale (2-4 sentences)
14. Body section ## Consequences: at least 2 positive, at least 1 negative, at least 1 neutral
15. At least 2 wikilinks using [[double-bracket]] syntax
16. density_score: 0.87
17. domain: "CEXAI stress test"
18. tags: [decision_record, pipeline, mode_b, model_selection, architecture]

Produce the artifact now. Start with --- on line 1.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[decision-record-builder]] | related | 0.54 |
| [[bld_instruction_decision_record]] | related | 0.50 |
| [[bld_architecture_decision_record]] | related | 0.42 |
| [[p10_lr_decision_record_builder]] | related | 0.41 |
| [[bld_knowledge_card_decision_record]] | related | 0.40 |
| [[bld_schema_decision_record]] | related | 0.40 |
| [[bld_config_decision_record]] | related | 0.35 |
| [[bld_output_template_decision_record]] | related | 0.35 |
| [[n00_decision_record_manifest]] | related | 0.34 |
| [[p01_kc_decision_record]] | related | 0.32 |
