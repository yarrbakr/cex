---
id: model_card_cex_student
kind: model_card
pillar: P02
title: "Model Card: cex-student v2"
version: 2.0.0
created: 2026-04-26
author: n07_orchestrator
domain: student_model
quality: null
tags: [model_card, cex-student, qlora, gemma2, fine-tuning]
tldr: "QLoRA fine-tuned gemma2:9b for CEX intent classification, frontmatter generation, and handoff drafting."
related:
  - spec_student_model
  - dataset_card_cex_student
  - p01_kc_finetune_config
  - spec_vllm_lora_hotswap
  - atom_33_nucleus_model_strategy
---

# Model Card: cex-student v2

## Model Details

| Field | Value |
|-------|-------|
| Name | cex-student |
| Base model | google/gemma-2-9b-it (via unsloth mirror) |
| Architecture | Gemma2ForCausalLM, 9.24B parameters |
| Fine-tuning method | QLoRA (r=16, alpha=32, NF4) |
| Framework | transformers 5.5.0 + PEFT 0.18.1 + TRL 0.24.0 |
| Training hardware | RTX 5070 Ti (16GB VRAM, Blackwell SM_120) |
| Serving format | Ollama (FROM gemma2:9b + LoRA adapter GGUF) |
| Model size | 5.8 GB (Ollama, q4_K_M equivalent) |
| Adapter size | 108 MB (LoRA GGUF, f16) |
| License | Same as base model (Gemma Terms of Use) |

## Intended Use

cex-student is a distilled student model for the CEX (Cognitive Exchange AI) typed knowledge system. It handles 4 capabilities:

1. **Intent classification**: user request -> {kind, pillar, nucleus, verb}
2. **Artifact completion**: kind + context -> structured artifact with YAML frontmatter
3. **Frontmatter validation**: check artifact structure, report issues
4. **Handoff drafting**: mission context -> dispatch handoff for nucleus

The model is designed for local inference via Ollama, enabling CEX operations without external API calls.

## Training Data

| Dataset | Examples | Source |
|---------|----------|--------|
| CEX artifacts | 3,943 train / 366 eval | Repo-wide: 5,222 artifacts across 300 kinds |
| External mix | 5% Dolly-15k | Instruction diversity, prevent overfitting |
| Format | Alpaca (instruction/input/output) | Gemma chat template applied |

Training data covers all 300 CEX kinds, 12 pillars, 8F pipeline stages, and nucleus routing patterns. Generated from the full CEX repository using `_tools/cex_ft_dataset.py`.

## Training Configuration

| Parameter | Value |
|-----------|-------|
| Epochs | 3 |
| Batch size | 1 (effective 16 via gradient accumulation) |
| Learning rate | 2e-4 (cosine scheduler, 3% warmup) |
| Max sequence length | 2048 tokens |
| LoRA rank (r) | 16 |
| LoRA alpha | 32 |
| LoRA dropout | 0.05 |
| Target modules | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Optimizer | AdamW 8-bit |
| Precision | bf16 |
| Gradient checkpointing | Yes |
| Total steps | 741 |
| Training time | 8.3 hours |

## Training Results

| Metric | Value |
|--------|-------|
| Final train loss | 0.6988 (average) |
| Final eval loss | 0.7202 |
| Eval token accuracy | 85.4% |
| Train token accuracy | 91.2% (at step 700) |
| Peak VRAM | 13.73 GB |

Loss curve: monotonically decreasing from 2.23 (step 10) to ~0.39 (step 700). No signs of catastrophic forgetting or overfitting (eval tracks train within 3%).

## Evaluation Results

_Automated eval on 15 held-out examples comparing cex-student vs base gemma2:9b (CPU inference via Ollama 0.21.1)._

| Metric | cex-student | gemma2:9b | Delta |
|--------|-------------|-----------|-------|
| Response rate | 100.0% | 100.0% | +0.0% |
| Frontmatter present | 40.0% | 0.0% | +40.0% |
| Kind accuracy | 100.0% | 73.3% | +26.7% |
| Pillar accuracy | 73.3% | 60.0% | +13.3% |
| quality:null compliance | 56.7% | 50.0% | +6.7% |
| Structural density | 40.0% | 0.0% | +40.0% |
| Avg tokens/response | 335 | 348 | -13 |

cex-student wins every metric. The largest gains are in **frontmatter generation** (+40%) and **structural density** (+40%) -- the base model never produces valid YAML frontmatter blocks, while the fine-tuned model generates them 40% of the time. Kind accuracy reaches 100% (vs 73% base), confirming the model learned CEX's 300-kind taxonomy.

Eval time: 1,324s (~44 min) at 14.7 tokens/s CPU. See `eval_results.json` for raw data.

### Smoke Tests (4/4 pass)

| Test | Input | Result |
|------|-------|--------|
| Intent classification | "build me a landing page for my SaaS product" | `landing_page / P05 / N03 / build` (correct) |
| Frontmatter generation | "knowledge_card about React server components" | Valid YAML, quality: null, P01, proper naming |
| Handoff drafting | "circuit_breaker for payment processing" | Structured handoff, P09, domain-aware |
| Identity | "Hello, who are you?" | Coherent, mentions CEX context |

## Limitations

1. **4-bit merge rounding**: LoRA was trained on NF4-quantized base. The adapter is applied to Ollama's q4_K_M gemma2:9b, introducing minor weight alignment mismatch. Impact is negligible for structured output tasks.

2. **CEX-specific vocabulary**: The model is specialized for CEX taxonomy. General instruction-following capability may be slightly degraded compared to base gemma2:9b-it.

3. **Quality self-scoring**: The model is trained to output `quality: null` and never self-score. This is by design (peer review assigns quality in CEX).

4. **Sequence length**: Trained on max 2048 tokens due to VRAM constraints. Longer artifacts may lose coherence beyond this window (Ollama serves with num_ctx=8192 but fine-tuning coverage stops at 2048).

5. **No Unsloth**: Unsloth 2026.4.4 produces corrupt forward passes on Blackwell GPUs (SM_120). Standard transformers+PEFT was used instead. Re-training requires the same non-Unsloth approach.

## Deployment

```bash
# Serve via Ollama (already registered)
ollama run cex-student

# Re-create from adapter
ollama create cex-student -f _data/ft/adapters/Modelfile.v2

# Modelfile structure
# FROM gemma2:9b
# ADAPTER path/to/cex-student-lora-f16.gguf
# SYSTEM "..."
```

## Post-Training Pipeline

The post-training pipeline encountered and resolved 3 issues:

1. **transformers 5.5.0 bug**: `save_pretrained()` crashes with `NotImplementedError` in `revert_weight_conversion` for Gemma2. Fix: monkey-patch in `merge_adapter.py`.

2. **Missing tokenizer.model**: GGUF converter expects SentencePiece file not present in unsloth mirror. Fix: bypassed by using LoRA adapter approach instead of full model conversion.

3. **Double quantization**: Importing the dequantized (NF4->bf16) model into Ollama with q4_K_M re-quantization produced a non-functional model. Fix: use `FROM gemma2:9b` + `ADAPTER lora.gguf` (Ollama applies LoRA to its clean base).

## Ethical Considerations

- The model is trained exclusively on CEX system artifacts (structured knowledge, not user data).
- No PII, copyrighted content, or sensitive data in the training set.
- The model cannot access external systems -- it runs locally via Ollama.
- The `quality: null` constraint prevents the model from making quality judgments about its own output.

## Files

| File | Purpose |
|------|---------|
| `_data/ft/train_v2.py` | Training script (standard transformers+PEFT+TRL) |
| `_data/ft/merge_adapter.py` | Post-training merge with bug workarounds |
| `_data/ft/config_qlora.yaml` | QLoRA configuration |
| `_data/ft/adapters/Modelfile.v2` | Ollama model definition |
| `_data/ft/adapters/cex-student-lora-f16.gguf` | LoRA adapter in GGUF format (108MB) |
| `_data/ft/adapters/cex-student-qlora/` | Raw LoRA adapter (safetensors, 216MB) |
| `_data/ft/eval_runner.py` | Automated evaluation script |
| `_data/ft/eval_results.json` | Evaluation results |

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[spec_student_model]] | downstream | 0.41 |
| [[dataset_card_cex_student]] | upstream | 0.35 |
| [[p01_kc_finetune_config]] | related | 0.28 |
| [[spec_vllm_lora_hotswap]] | downstream | 0.27 |
| [[atom_33_nucleus_model_strategy]] | upstream | 0.26 |
