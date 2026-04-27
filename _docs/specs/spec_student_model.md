---
id: spec_student_model
kind: constraint_spec
pillar: P06
title: "Spec -- Distilled Student Model (cex-student)"
version: 1.1.0
created: 2026-04-25
author: n07_orchestrator
domain: knowledge-distillation
quality_target: 9.0
status: SPEC
scope: N05_operations
depends_on: [plan_STUDENT_MODEL]
tags: [spec, fine-tuning, qlora, gemma2, student-model, distillation, ollama]
tldr: "Train 1 universal QLoRA model on gemma2:9b using ~8,635 pairs from 6,255 verified repo assets. 7 generators, 6 waves, public release via ollama pull."
density_score: 0.95
keywords: [knowledge distillation, model cascade, qlora, gemma2, fine-tuning, unsloth, gguf, ollama]
8f: F6_produce
---

# Spec -- Distilled Student Model (cex-student)

## 1. PROBLEM

N07 dispatches every task to Opus ($15/M output) or Sonnet ($3/M). Structural tasks
(intent classification, frontmatter validation, handoff drafting) do not need frontier
reasoning -- they need pattern recognition from a model trained on CEX's typed knowledge.

The old fine-tuning dataset (`_data/ft/ft_all.jsonl`, 2,081 examples) has critical flaws:
- 46% kind coverage (139/300) -- 300 kinds have ZERO training examples
- 88% descriptive, 12% construction -- model learns to EXPLAIN, not PRODUCE
- 32% structured YAML output -- 68% are markdown-only
- 15.5% YAML namespace compliance -- most outputs lack proper id patterns
- 1.9% PT-BR contamination (40 examples) -- violates EN-only policy

## 2. VISION

One universal fine-tuned model (`cex-student`) that:
1. Classifies user intent into `{kind, pillar, nucleus, verb}` across all 300 kinds
2. Produces structured artifacts (YAML frontmatter + markdown body)
3. Validates frontmatter against pillar schemas
4. Drafts dispatch handoffs for nuclei

Architecture: **model cascade** -- student handles structural tasks locally (0 cost,
<500ms), Opus reserved for judgment-only tasks (creative, complex reasoning).

### Current State vs Target

| Dimension | CURRENT | TARGET |
|-----------|---------|--------|
| Dataset | 2,081 pairs, 300 kinds | ~8,635 pairs, 300 kinds |
| Task mix | 88% descriptive | 48% construction, 26% classification |
| YAML output rate | 32% | >= 95% |
| Kind coverage | 46% (139/300) | 100% (300/300) |
| Model files | 7 stale Modelfiles + 7 stale JSONL | 1 Modelfile + 1 dataset |
| Inference cost | $0.003-0.015/call (API) | $0/call (local Ollama) |
| Latency | 1-3s (API) | <500ms (GPU) / <3s (CPU) |

## 3. DECISIONS (locked, LLM-optimal defaults)

| # | Decision | Choice | Rationale |
|---|----------|--------|-----------|
| DP1 | External dataset mixing | 5% general instruction data (Alpaca-cleaned) | Prevents catastrophic forgetting of general reasoning |
| DP2 | Training epochs | 3 (conservative) | 9K examples sufficient; 5 epochs risks overfit on small task types |
| DP3 | Context window | 8192 training / 32768 inference | 8K during training (faster, fits VRAM); 32K in Modelfile for production |
| DP4 | Public model name | `cex-student` | Matches cascade terminology; `cexai-9b` too generic |

## 4. ARTIFACTS

### Wave 1: Dataset Infrastructure (2 artifacts, parallel with W1b)

| # | Action | Path | Kind | Est. Size | Notes |
|---|--------|------|------|-----------|-------|
| 1 | CREATE | `_tools/cex_ft_dataset.py` | cli_tool | 25KB | 7 generators + CLI (--generate, --stats, --validate, --export) |
| 2 | CREATE | `_data/ft/generator_config.yaml` | env_config | 2KB | Per-generator sampling rates, dedup thresholds, source paths |

### Wave 1b: GPU Compatibility (1 artifact, parallel with W1)

| # | Action | Path | Kind | Est. Size | Notes |
|---|--------|------|------|-----------|-------|
| 3 | CREATE | `_data/ft/gpu_compat_report.md` | knowledge_card | 3KB | RTX 5070 Ti cu128 validation: PyTorch, Unsloth, bitsandbytes, CUDA |

### Wave 2: Dataset Generation (3 artifacts)

| # | Action | Path | Kind | Est. Size | Notes |
|---|--------|------|------|-----------|-------|
| 4 | CREATE | `_data/ft/cex_student_train.jsonl` | eval_dataset | ~14MB | ~7,770 training pairs (300 kinds) |
| 5 | CREATE | `_data/ft/cex_student_eval.jsonl` | eval_dataset | ~1.5MB | ~865 eval pairs (30 holdout kinds) |
| 6 | CREATE | `_data/ft/dataset_card.md` | dataset_card | 4KB | HuggingFace-format card: composition, splits, generators, license |

### Wave 3: Training Configuration (2 artifacts)

| # | Action | Path | Kind | Est. Size | Notes |
|---|--------|------|------|-----------|-------|
| 7 | CREATE | `_data/ft/config_qlora.yaml` | finetune_config | 3KB | Full QLoRA hyperparameters (see section 5) |
| 8 | CREATE | `_data/ft/train.py` | code_executor | 8KB | Unsloth training script, gemma2 chat template, wandb logging |

### Wave 4: Training (1 artifact)

| # | Action | Path | Kind | Est. Size | Notes |
|---|--------|------|------|-----------|-------|
| 9 | PRODUCE | `_data/ft/adapters/cex-student-qlora/` | finetune_config | ~200MB | QLoRA adapter weights (overnight GPU job) |

### Wave 5: Export + Eval (4 artifacts, parallel)

| # | Action | Path | Kind | Est. Size | Notes |
|---|--------|------|------|-----------|-------|
| 10 | PRODUCE | `_data/ft/adapters/cex-student-Q4_K_M.gguf` | model_card | ~5GB | Merged + quantized GGUF for Ollama |
| 11 | REWRITE | `_data/ft/adapters/cex-student.Modelfile` | env_config | 1KB | Update ADAPTER path to GGUF |
| 12 | CREATE | `_data/ft/eval_results.md` | benchmark | 5KB | Intent accuracy, frontmatter F1, handoff structural F1, per-task breakdown |
| 13 | CREATE | `_data/ft/eval_runner.py` | benchmark | 6KB | Automated eval: loads eval.jsonl, runs inference, scores |

### Wave 6: Integration + Public Release (4 artifacts, parallel)

| # | Action | Path | Kind | Est. Size | Notes |
|---|--------|------|------|-----------|-------|
| 14 | CREATE | `.cex/config/student_model.yaml` | env_config | 3KB | Full cascade routing: task types, kind overrides, quality gates, fallback chain (section 10) |
| 15 | REWRITE | `_tools/cex_router.py` | router | +50 lines | Add student model as first-pass in cascade |
| 16 | CREATE | `_data/ft/MODEL_CARD.md` | model_card | 4KB | HuggingFace model card: training, eval, usage, license |
| 17 | REWRITE | `README.md` | context_doc | +20 lines | Add "Local Model" section with ollama pull instructions |

**Total: 17 artifacts across 6 waves.**

## 5. QLORA CONFIGURATION (from N01 research)

```yaml
# config_qlora.yaml
base_model: "google/gemma-2-9b-it"
framework: unsloth
method: qlora

quantization:
  bits: 4
  quant_type: nf4
  double_quant: true
  compute_dtype: bfloat16

lora:
  r: 16
  alpha: 32
  dropout: 0.05
  target_modules: [q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj]
  bias: none

training:
  epochs: 3
  batch_size: 2
  gradient_accumulation_steps: 8
  effective_batch_size: 16  # 2 * 8
  learning_rate: 2e-4
  lr_scheduler: cosine
  warmup_ratio: 0.03
  max_seq_length: 8192
  weight_decay: 0.01
  fp16: false
  bf16: true
  gradient_checkpointing: true
  optim: adamw_8bit
  seed: 42
  save_strategy: steps
  save_steps: 500
  save_total_limit: 3
  load_best_model_at_end: true
  metric_for_best_model: eval_loss
  early_stopping_patience: 3

dataset:
  format: alpaca
  train_path: "_data/ft/cex_student_train.jsonl"
  eval_path: "_data/ft/cex_student_eval.jsonl"
  chat_template: gemma2  # MUST match Ollama inference template

export:
  merge_adapter: true
  quantization_method: q4_k_m
  output_dir: "_data/ft/adapters/"

hardware:
  gpu: "RTX 5070 Ti"
  vram: "16GB"
  cuda: "13.1"
  pytorch_index: "https://download.pytorch.org/whl/cu128"
  estimated_vram_usage: "~8GB (4-bit QLoRA)"
  estimated_time: "4h GPU / 24h CPU"
```

## 6. DATASET GENERATORS (7 total, ~8,635 pairs)

### G1: Artifact Completion (46.3%, ~4,000 pairs)

Source: 6,255 verified artifacts with frontmatter + kind + body > 200 chars.
Dedup: hash(output[:500]) yields 6,248 unique (0.11% collision rate).
Sampling: select ~4,000 from 6,248 via stratified sampling by kind to ensure
all 300 kinds are represented (cap at 20 examples/kind, floor at 3/kind).
This is a DOWNSAMPLE from available data, not a dedup bottleneck.
Format:
```json
{
  "instruction": "Produce a {kind} artifact for domain: {domain}. Follow the 8F pipeline.",
  "input": "Kind: {kind}\nPillar: {pillar}\n8F: {8f}\nKeywords: {keywords}\nPurpose: {purpose}",
  "output": "{full artifact: frontmatter + body}",
  "task_type": "artifact_completion",
  "kind": "{kind}",
  "pillar": "{pillar}",
  "source": "repo_artifact"
}
```

### G2: Intent Classification (19.7%, ~1,700 pairs)

Source: kinds_meta.json (300 descriptions) + prompt_compiler (296 patterns) + 23 KCs with user_says.
Coverage: ALL 300 kinds guaranteed. Signal richness varies:
- Tier 1 (23 kinds): user_says + aliases + patterns = 8-10 variants each (~200 pairs)
- Tier 2 (300 kinds): description + 1-2 patterns = 5-6 variants each (~1,450 pairs)
- Tier 3 (4 kinds missing from PC): description only = 3 variants each (~12 pairs)

Method (3-phase):
1. **Template expansion** (offline, 0 tokens): combine description fragments + PC patterns +
   verb variations (create/build/make/set up/configure) per kind. Yields 2-3 variants/kind.
2. **Ollama paraphrase** ($0, local): for kinds with < 5 variants after phase 1, send
   description to llama3.1:8b with prompt "Rephrase this as 3 different user requests."
   Yields 3 additional variants/kind for ~300 kinds (~25 min on GPU).
3. **KC enrichment** (offline): for 23 kinds with user_says/aliases, add all as-is.

Output format:
```
kind: {kind}
pillar: {pillar}
nucleus: {nucleus}
verb: {verb}
confidence: {score}
```

### G3: Frontmatter Validation (15.9%, ~1,500 pairs)

Source: 750 valid frontmatters from compiled YAMLs + 750 synthetically corrupted.
Corruption types: missing required fields, wrong types, invalid enum values, extra fields.
Ground truth: pillar `_schema.yaml` files.

### G4: Handoff Drafting (3.6%, ~335 pairs)

Source: 35 real handoffs + 60 specs (5 synthetic handoffs per spec).
Gold-standard pairs -- every example is handcrafted quality.

### G5: 8F Pipeline Reasoning (6.4%, ~600 pairs)

Source: P03 instruction ISOs + P07 eval ISOs per builder (301 builders).
Method: Extract procedure from P03, quality gates from P07, synthesize 8F trace.

### G6: Vocabulary + Terminology (5.3%, ~500 pairs)

Source: metaphor_dictionary (19KB) + 7 vocabulary KCs + .claude/rules/.
Teaches CEX-to-industry terminology mapping.

### G7: Error Correction (bonus, ~300 pairs)

Source: P11 feedback ISOs (anti-examples + correction protocols per builder).
Teaches diagnose-and-fix, not just produce.

### Post-processing pipeline

1. **Dedup**: hash(instruction + output[:500]), remove collisions
2. **Length filter**: drop pairs where output < 200 chars
3. **Language filter**: reject any pair with PT-BR contamination (regex check)
4. **YAML check**: verify structured output pairs parse as valid YAML
5. **Kind-level split**: all examples of a given kind go to train OR eval, never both.
   This prevents near-duplicate ISOs from inflating eval metrics (data contamination guard).
   Split: 300 kinds in train (90%), 30 kinds held out for eval (10%).
6. **Stratified holdout**: the 30 eval kinds are selected proportionally across pillars
   (at least 2 per pillar) for generalization testing.
7. **External mix**: 5% Alpaca-cleaned general instruction pairs shuffled into train only

## 7. DEPENDENCY GRAPH

```
W1  [dataset tool]  ─────────────────────┐
W1b [GPU compat]  ───────────────────────┐│
                                         ││
W2  [generate ~8,635 pairs]  ←───────────┘│
                                          │
W3  [QLoRA config + train.py]  ←──────────┘
         |
W4  [train overnight]  ←── W3
         |
    ┌────┴────┐
    v         v
W5a [GGUF]  W5b [eval]
    |         |
    v         v
W6a [wire cascade]  W6b [public release]
```

## 8. WAVE EXECUTION PLAN

| Wave | Tasks | Nucleus | Duration | Depends On |
|------|-------|---------|----------|------------|
| W1 | #1-2 (dataset tool + config) | N05 | 1 session | -- |
| W1b | #3 (GPU compat check) | N05 | 30 min | -- (parallel with W1) |
| W2 | #4-6 (generate dataset) | N05 | 1 session | W1 |
| W3 | #7-8 (QLoRA config + train.py) | N05 | 30 min | W2, W1b |
| W4 | #9 (train overnight) | N05 (GPU) | 4h GPU / 24h CPU | W3 |
| W5 | #10-13 (export + baseline eval + FT eval) | N05 | 1 session | W4 |
| W6 | #14-17 (wire + public) | N07 + N05 | 1 session | W5 |

## 9. CRITICAL IMPLEMENTATION NOTES

### Chat template alignment (MANDATORY)

Gemma2 uses `<start_of_turn>user\n{msg}<end_of_turn>\n<start_of_turn>model\n{response}<end_of_turn>`.
The training script MUST use this exact template. Mismatch between training and Ollama
inference produces gibberish. Unsloth's `get_chat_template("gemma")` handles this.

### GGUF export path

```python
# In train.py after training completes:
model.save_pretrained_gguf(
    "_data/ft/adapters/",
    tokenizer,
    quantization_method="q4_k_m"
)
# Then: ollama create cex-student -f _data/ft/adapters/cex-student.Modelfile
```

### Windows cu128 requirement

RTX 5070 Ti (Blackwell, SM_120) requires CUDA 12.8+ wheels:
```bash
pip install torch --index-url https://download.pytorch.org/whl/cu128
```
If cu128 wheels are not available for Windows, fall back to WSL2 Ubuntu.

### Baseline evaluation (MANDATORY before training proves value)

Before declaring fine-tuning successful, eval_runner.py MUST run the same eval set
against base gemma2:9b-it (no fine-tuning, same system prompt from Modelfile).
This establishes the baseline. Acceptance: fine-tuned model must beat baseline by
at least 5 percentage points on intent accuracy and frontmatter F1. If it doesn't,
the fine-tuning added no value and we investigate before public release.

### Holdout validation

30 kinds (10%) are completely withheld from training. The model must demonstrate
generalization to unseen kinds via structural understanding of the 8F pipeline and
pillar schemas, not memorization.

### Modelfile transition (W5, artifact #11)

Before GGUF export (LoRA adapter mode):
```
FROM gemma2:9b
ADAPTER ./cex-student-qlora/
```

After GGUF export (merged quantized model):
```
FROM ./cex-student-Q4_K_M.gguf
# No ADAPTER line -- weights are merged into the GGUF
```

The SYSTEM, PARAMETER, and other directives remain unchanged.
Run `ollama create cex-student -f cex-student.Modelfile` after the rewrite.

## 10. CASCADE ROUTING SPEC (student_model.yaml)

Wave 6 artifact #14 must define these routing rules:

### Task-type routing (what the student handles)

```yaml
student_model:
  enabled: true
  provider: ollama
  model: cex-student
  inference_url: "http://localhost:11434"

  structural_tasks:         # Student handles (0 cost, <500ms)
    - artifact_completion
    - intent_classification
    - frontmatter_validation
    - vocabulary_terminology
    - handoff_drafting

  hybrid_tasks:             # Student tries first, escalate on QG failure
    - error_correction
    - 8f_pipeline_reasoning

  opus_only_tasks:          # Always route to Opus
    - creative_ideation
    - architectural_design
    - research_synthesis
    - complex_reasoning
```

### Kind-level overrides

```yaml
  kind_overrides:
    # These ALWAYS route to Opus regardless of task type
    browser_tool: opus        # requires_live_tools
    mcp_server: opus          # requires_live_tools
    interactive_demo: opus    # requires_live_tools
    computer_use: opus        # requires_live_tools
    reasoning_trace: opus     # judgment-heavy
    axiom: opus               # foundational, needs expert
    decision_record: opus     # judgment-heavy
    constraint_spec: opus     # judgment-heavy
```

### Quality gates for escalation

```yaml
  quality_gates:
    yaml_must_parse:
      applies_to: [artifact_completion, frontmatter_validation]
      check: "output contains valid YAML between --- markers"
      on_failure: escalate_to_opus

    confidence_threshold:
      applies_to: [intent_classification]
      threshold: 0.80
      on_failure: escalate_to_opus

    schema_compliance:
      applies_to: [artifact_completion, handoff_drafting]
      check: "required frontmatter fields present per _schema.yaml"
      on_failure: escalate_to_opus

  fallback_chain:
    - claude-haiku-4-5-20251001   # Fast, cheap
    - claude-sonnet-4-6            # Capable
    - claude-opus-4-6              # Last resort

  performance:
    max_tokens: 4096
    timeout_seconds: 3
    target_latency_ms: 500
```

### Rollback plan

If the fine-tuned model scores BELOW baseline + 5% on any acceptance criterion:
1. Disable student routing (`enabled: false` in student_model.yaml)
2. All tasks fall through to existing nucleus_models.yaml routing (Opus/Sonnet)
3. Investigate: check training loss curves, eval per-task breakdown, data quality
4. Do NOT publish to HuggingFace or enable ollama pull until resolved

## 11. ACCEPTANCE CRITERIA

| # | Criterion | Threshold | Measurement |
|---|-----------|-----------|-------------|
| 1 | Kind coverage in training | 270/300 (90%) | Count unique `kind` in train.jsonl (30 held out) |
| 2 | Intent classification accuracy | >= 85% | Eval kinds, exact match on kind field |
| 3 | Frontmatter validation F1 | >= 90% | Eval validation pairs, field-level F1 |
| 4 | YAML output rate | >= 95% | % of artifact_completion outputs that parse as valid YAML |
| 5 | Inference latency (GPU) | < 500ms/call | Median over 100 eval samples on RTX 5070 Ti |
| 6 | Inference latency (CPU) | < 3s/call | Median over 100 eval samples |
| 7 | Zero tech debt | 1 Modelfile, 1 dataset, 1 model | No stale splits, no phantom adapters |
| 8 | Public release | HF model card + ollama pull | Model downloadable, card published |
| 9 | N07 cascade wired | student_model.yaml active | Structural tasks route to student in cex_router |
| 10 | Holdout generalization | >= 70% intent accuracy on 30 unseen kinds | Tests structural understanding vs memorization |
| 11 | Beats baseline | >= 5pp above base gemma2:9b | Same eval set, same system prompt, no fine-tuning |
| 12 | Handoff structural F1 | >= 80% | Field-level match (nucleus, mission, wave correct) |

## 11. RISK MITIGATION

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| cu128 wheels unavailable on Windows | Medium | Blocks training | WSL2 Ubuntu fallback; test in W1b |
| Gemma2 chat template mismatch | High if ignored | Gibberish output | Use `get_chat_template("gemma")` in Unsloth; verify before full train |
| Overfitting on small task types (G4, G7) | Medium | Low recall on handoffs | Upsample G4/G7 2x; early stopping on eval loss |
| VRAM OOM during training | Low | Training crash | gradient_checkpointing=true; batch_size=2 is conservative |
| Holdout kinds too hard | Low | Misleading eval | Select holdout kinds proportionally across pillars |
| Training crash loses progress | Medium | Hours wasted | Checkpoint every 500 steps, keep best 3 (section 5) |
| Fine-tuned model worse than base | Low | Wasted effort | Baseline eval mandatory (section 9); rollback plan (section 10) |
| Data contamination inflates eval | Medium | False confidence | Kind-level split: no kind appears in both train and eval |
| G2 thin signal for 300 kinds | High | Weak intent classifier | Ollama paraphrase phase 2 (section 6, G2); accept 5-7 variants |
| 4 kinds missing from prompt compiler | Low | 4 kinds undertrained | Manual 3-variant authoring for c2pa_manifest, e2e_eval, software_project, tagline |

## 12. REFERENCE

| Asset | Path |
|-------|------|
| Plan | `.cex/runtime/plans/plan_STUDENT_MODEL.md` |
| Modelfile | `_data/ft/adapters/cex-student.Modelfile` |
| Old dataset (reference only) | `_data/ft/ft_all.jsonl` |
| Kind registry | `.cex/kinds_meta.json` |
| Pillar schemas | `N00_genesis/P{01-12}_*/_schema.yaml` |
| Builder ISOs | `archetypes/builders/{kind}-builder/bld_*.md` |
| Prompt compiler | `N00_genesis/P03_prompt/layers/p03_pc_cex_universal.md` |
| Metaphor dictionary | `_docs/specs/spec_metaphor_dictionary.md` |
| Heuristic tool | `_tools/cex_seed_heuristic.py` |
| Nucleus defs | `N0{0-7}_*/P08_architecture/nucleus_def_n0{0-7}.md` |
| Real handoffs | `.cex/runtime/handoffs/*.md` |
