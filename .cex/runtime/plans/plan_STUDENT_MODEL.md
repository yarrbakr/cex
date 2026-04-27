---
id: plan_STUDENT_MODEL
kind: plan
created: 2026-04-25
status: W3_COMPLETE_AWAITING_TRAINING
author: n07_orchestrator
---

# Plan: Distilled Student Model (cex-student)

## Goal

Train 1 universal fine-tuned model that knows all 300 kinds, 12 pillars, 8F pipeline,
nucleus routing, and CEX vocabulary. Serves as N07's local secretariat (industry:
distilled student model in a model cascade). Public release via `ollama pull`.

## Repo Asset Audit (12,088 trainable assets)

| Source | Count | In old FT? | Training value | Generator |
|--------|-------|-----------|----------------|-----------|
| Kind KCs | 309 | Partial (139 kinds) | CRITICAL -- kind definitions + boundaries | G1, G2 |
| Builder ISOs (12 per kind) | 3,647 | Partial | HIGH -- teaches 8F pipeline per kind | G1, G5 |
| Nucleus artifacts | 1,266 | Partial | HIGH -- real artifacts as completion examples | G1 |
| Compiled YAMLs | 5,597 | No | MEDIUM -- structured frontmatter ground truth | G3 |
| Agent definitions | 302 | No | HIGH -- teaches agent structure for all builders | G1 |
| Tools (Python) | 196 | No | LOW -- code, less relevant for student | -- |
| Templates | 141 | No | HIGH -- output format training | G1 |
| SDK modules | 104 | No | LOW -- code, not relevant | -- |
| Specs | 63 | No | HIGH -- blueprint structure for handoff drafting | G4 |
| Handoff examples | 35 | No | CRITICAL -- secretariat core task | G4 |
| Crew templates | 28 | No | MEDIUM -- orchestration patterns | G5 |
| Rules + Commands + Skills | 44 | No | HIGH -- behavioral instructions | G6 |
| Agent cards | 14 | No | CRITICAL -- routing ground truth | G2 |
| Pillar schemas | 12 | No | CRITICAL -- structural ground truth | G3 |
| Nucleus defs | 8 | No | CRITICAL -- routing ground truth | G2 |
| Vocabulary KCs | 9 | No | HIGH -- domain terminology | G6 |
| Prompt compiler | 1 (33KB) | No | CRITICAL -- 300 kind patterns | G2 |
| Metaphor dictionary | 1 (19KB) | No | HIGH -- CEX-to-industry mapping | G6 |
| kinds_meta.json | 300 entries | No | CRITICAL -- full taxonomy | G2 |

Old dataset: 2,081 examples from 139 kinds (17% of assets, 46% of kinds).

## Old Dataset Quality Audit

| Metric | Value | Problem |
|--------|-------|---------|
| Kinds coverage | 139/300 (46%) | 161 kinds have ZERO training examples |
| Instruction types | 88% descriptive, 12% construction | Model learns to EXPLAIN, not PRODUCE |
| Structured output (YAML) | 32% | 68% are markdown-only -- weak for artifact generation |
| YAML namespace compliance | 15.5% | Most structured outputs lack proper id patterns |
| PT-BR contamination | 1.9% (40 examples) | Violates EN-only policy |
| Average output length | 2,954 chars | High variance (132 - 16,000) |

Verdict: old dataset is a foundation but critically flawed for artifact production tasks.

## Dataset Generation Strategy (7 generators)

### G1: Artifact Completion (primary task, 48.8%)
```
instruction: "Produce a {kind} artifact for domain: {domain}. Follow the 8F pipeline."
input: "Kind: {kind}\nPillar: {pillar}\n8F: {8f}\nKeywords: {keywords}\nPurpose: {purpose}"
output: {full artifact: frontmatter + body}
```
- Source: 7,230 good artifacts (body > 200 chars) from all repo locations
- Sampling: prioritize kinds with >5 examples, deduplicate ISOs by hash(output[:500])
- Post-dedup estimate: ~2,800 unique + ~1,200 from non-ISO artifacts = **~4,000 pairs**

### G2: Intent Classification (secretariat core, 26.5%)
```
instruction: "Classify this user request into the CEX taxonomy."
input: "{natural language request}"
output: "kind: {kind}\npillar: {pillar}\nnucleus: {nucleus}\nverb: {verb}\nconfidence: {score}"
```
- Source: kinds_meta.json (300 descriptions) + prompt_compiler (300 pattern sets) + nucleus_defs (routing)
- Method: 10 synthetic phrasings per kind (paraphrase description, aliases, user_says from KCs)
- Coverage: ALL 300 kinds, not just 139 = **~2,500 pairs**

### G3: Frontmatter Validation (quality pre-screen, 15.9%)
```
instruction: "Validate this artifact frontmatter against the {kind} schema."
input: "{frontmatter YAML}"
output: "valid: {true|false}\nissues: [{field}: {error}]\nsuggestions: [{fix}]"
```
- Source: 750 valid frontmatters (from compiled YAMLs) + 750 synthetically corrupted
- Corruption types: missing required fields, wrong types, invalid values, extra fields
- Uses pillar schemas as ground truth for what fields are required = **~1,500 pairs**

### G4: Handoff Drafting (secretariat core, 3.6%)
```
instruction: "Draft a dispatch handoff for nucleus {nucleus}."
input: "Mission: {goal}\nKind: {kind}\nWave: {N}\nDecisions: {manifest}"
output: "{complete handoff markdown with context, artifact refs, expected output}"
```
- Source: 35 real handoffs + 60 specs (5 synthetic handoffs per spec)
- Low count but CRITICAL -- every pair is gold = **~335 pairs**

### G5: 8F Pipeline Reasoning (teaches HOW to build, 6.4%)
```
instruction: "Explain the 8F pipeline for building a {kind} artifact."
input: "Kind: {kind}\nPillar: {pillar}\nBuilder: {kind}-builder (12 ISOs)"
output: "F1 CONSTRAIN: ...\nF2 BECOME: ...\n...F8 COLLABORATE: ..."
```
- Source: P03 instruction ISOs + P07 eval ISOs per builder (303 builders)
- Method: extract procedure from P03, quality gates from P07, synthesize 8F trace
- Also includes error correction pairs from P11 feedback ISOs = **~600 pairs**

### G6: Vocabulary + Terminology (teaches language, 5.3%)
```
instruction: "Translate this CEX concept to industry terminology."
input: "CEX term: {metaphor}\nContext: {usage}"
output: "Industry term: {standard}\nFramework: {source}\nDefinition: {def}"
```
- Source: metaphor_dictionary entries + 7 vocabulary KCs (50 terms each) + rules
- Also teaches behavioral instructions from .claude/rules/ = **~500 pairs**

### G7: Error Correction (bonus, from P11 ISOs)
```
instruction: "Fix this broken {kind} artifact. It failed quality gate."
input: "{broken artifact with specific failures marked}"
output: "{fixed artifact + explanation of what was wrong and why}"
```
- Source: P11 feedback ISOs (anti-examples + correction protocols per builder)
- Teaches the model to DIAGNOSE and FIX, not just produce = **~300 pairs**

## Final Dataset Composition

| Generator | Pairs | % | Task type |
|-----------|-------|---|-----------|
| G1: Artifact Completion | 4,000 | 42.4% | artifact_completion |
| G2: Intent Classification | 2,500 | 26.5% | intent_classification |
| G3: Frontmatter Validation | 1,500 | 15.9% | frontmatter_validation |
| G5: 8F Pipeline Reasoning | 600 | 6.4% | 8f_pipeline |
| G6: Vocabulary | 500 | 5.3% | vocabulary |
| G4: Handoff Drafting | 335 | 3.6% | handoff_drafting |
| G7: Error Correction | 300 | -- | error_correction (bonus) |
| **TOTAL** | **~9,435** | | |

Post-dedup estimate: ~8,500 training + ~935 eval (90/10 stratified split).
Holdout: 30 kinds (10%) completely unseen in training for generalization testing.

## Format

Alpaca JSONL with metadata tags:
```json
{
  "instruction": "...",
  "input": "...",
  "output": "...",
  "task_type": "artifact_completion|intent_classification|frontmatter_validation|...",
  "kind": "agent",
  "pillar": "P02",
  "source": "repo_artifact|kinds_meta|compiled_yaml|handoff|iso|vocabulary"
}
```

## Tasks

| # | Task | Nucleus | Artifacts | Size | Depends On |
|---|------|---------|-----------|------|------------|
| 1 | **Dataset builder tool** (`_tools/cex_ft_dataset.py`) | N05 | 1 | L | -- |
|   | 7 generators as described above. CLI: --generate, --stats, --validate, --export ||||
| 2 | **Generate fresh dataset** | N05 | 3 | L | 1 |
|   | `cex_student_train.jsonl` + `cex_student_eval.jsonl` + `dataset_card.md` ||||
| 3 | **GPU compatibility check** | N05 | 1 | S | -- |
|   | Test Unsloth/PyTorch/bitsandbytes on RTX 5070 Ti Blackwell. Benchmark. ||||
| 4 | **QLoRA training config** | N03 | 2 | M | 2, 3 |
|   | `config_qlora.yaml` + `train.py` (Unsloth, gemma2:9b, 16GB target) ||||
| 5 | **Clean tech debt** | N07 | -- | S | -- |
|   | DONE: 7 stale JSONL + 7 Modelfiles deleted, 1 universal Modelfile created ||||
| 6 | **Train model** | N05 | 1 | L | 4 |
|   | QLoRA overnight. Output: `cex-student-qlora/` adapter weights ||||
| 7 | **Export GGUF + Ollama register** | N05 | 2 | M | 6 |
|   | Merge adapter, quantize Q4_K_M, `ollama create cex-student` ||||
| 8 | **Eval + benchmark** | N05 | 2 | M | 7 |
|   | Intent accuracy, frontmatter F1, handoff BLEU vs baselines ||||
| 9 | **Wire into N07 cascade** | N07 | 2 | M | 8 |
|   | student_model.yaml config + cex_router_v2.py integration ||||
| 10 | **Public release** | N07 | 2 | S | 7, 8 |
|   | HuggingFace model card + ollama pull instructions + README ||||

## Dependency Graph

```
T5 (debt) ---- DONE
T3 (GPU) ───────────────────────────────┐
T1 (dataset tool) ──→ T2 (generate) ──→ T4 (config) ──→ T6 (train overnight)
                                                              |
                                                              v
                                                         T7 (export GGUF)
                                                              |
                                                         ┌────┴────┐
                                                         v         v
                                                    T8 (eval)  T10 (public)
                                                         |
                                                         v
                                                    T9 (wire N07)
```

## Waves

| Wave | Tasks | Duration |
|------|-------|----------|
| W1 (parallel) | T1 (dataset tool) + T3 (GPU check) | 1 session |
| W2 | T2 (generate ~9,435 pairs) | 1 session |
| W3 | T4 (QLoRA config, depends on GPU result) | 30 min |
| W4 | T6 (train overnight: 4h GPU / 24h CPU) | overnight |
| W5 (parallel) | T7 (export) + T8 (eval) | 1 session |
| W6 (parallel) | T9 (wire cascade) + T10 (public) | 1 session |

## Base Model

| Candidate | VRAM (QLoRA 4-bit) | CEX bench | Decision |
|-----------|-------------------|-----------|----------|
| **gemma2:9b** | ~6GB | 7/7 structural | LOCKED |
| llama3.1:8b | ~5GB | 5/7 agentic | Backup if gemma2 FT fails |
| qwen3:14b | ~9GB | 3/7 | Disqualified (thinking-budget) |

## Success Criteria

- [ ] Coverage: all 300 kinds in training data (0 gaps)
- [ ] Intent classification accuracy >= 85% on eval (300 kinds)
- [ ] Frontmatter validation F1 >= 90%
- [ ] Artifact completion: YAML output rate >= 95% (vs 32% in old dataset)
- [ ] Inference latency < 500ms/call (GPU) or < 3s (CPU)
- [ ] Zero tech debt: 1 Modelfile, 1 dataset, 1 model
- [ ] Public: HF model card + ollama pull
- [ ] N07 cascade: student handles structural tasks, Opus for judgment only

## Open Questions (for /guide)

1. **External dataset mixing**: Mix in open-source instruction-tuning data? (N01 researching)
2. **Training epochs**: 3 epochs (conservative) vs 5 (aggressive)?
3. **Context window**: 32K (Modelfile default) vs 8K (faster, cheaper)?
4. **Public model name**: `cex-student` vs `cexai-9b` vs other?
