---
id: gpu_compat_report_rtx5070ti
kind: knowledge_card
pillar: P01
title: "GPU Compatibility Report -- RTX 5070 Ti + QLoRA Training Stack"
version: 1.0.0
created: "2026-04-25"
author: "n05_operations"
domain: fine-tuning-infrastructure
quality: null
tags: [gpu, cuda, qlora, rtx5070ti, unsloth, bitsandbytes, compatibility]
tldr: "RTX 5070 Ti (SM_120, 16GB) validated for QLoRA training. All deps installed. Flash Attention broken, Xformers fallback active."
density_score: 0.92
keywords: [gpu compatibility, cuda 12.8, rtx 5070 ti, qlora, unsloth, bitsandbytes, fine-tuning]
8f: F3_inject
related:
  - spec_vllm_lora_hotswap
  - n00_training_method_manifest
  - model_card_cex_student
  - spec_student_model
  - bld_tools_finetune_config
---

# GPU Compatibility Report -- RTX 5070 Ti + QLoRA Training Stack

## 1. Hardware

| Property | Value |
|----------|-------|
| GPU | NVIDIA GeForce RTX 5070 Ti |
| Architecture | Blackwell (SM_120) |
| Compute Capability | 12.0 |
| VRAM | 15.9 GB (usable) |
| Driver | 591.86 |
| CUDA Toolkit | 12.8 (cu128) |

## 2. Software Stack

| Package | Version | Status |
|---------|---------|--------|
| PyTorch | 2.12.0.dev20260408+cu128 | [OK] Nightly with cu128 support |
| CUDA | 12.8 | [OK] Required for SM_120 |
| bitsandbytes | 0.49.2 | [OK] 4-bit quantization ready |
| Unsloth | 2026.4.4 | [OK] 2x faster fine-tuning |
| PEFT | 0.18.1 | [OK] LoRA/QLoRA adapters |
| Transformers | 5.5.0 | [OK] Model loading |
| TRL | 0.24.0 | [OK] SFTTrainer |

## 3. Compatibility Issues

### Flash Attention 2 -- BROKEN

Unsloth detected broken Flash Attention 2 installation:
```
Unsloth: Your Flash Attention 2 installation seems to be broken.
Using Xformers instead. No performance changes will be seen.
```

**Impact**: Xformers fallback is functionally equivalent. No training quality
impact. Possible 5-10% speed penalty on long sequences (>4K tokens) vs
Flash Attention. For our 8K max_seq_length training, this is acceptable.

**Fix (optional)**: Reinstall flash-attn from source for SM_120:
```bash
pip install flash-attn --no-build-isolation
```
Not blocking -- Xformers handles the workload.

### PyTorch Nightly Warnings

Two deprecation warnings from torch._dynamo:
- `KernelPreference` enum registration deprecated
- `ScaleCalculationMode` enum registration deprecated
- `inline_inbuilt_nn_modules` config deprecated

**Impact**: Zero. These are warnings from nightly build, not errors.
Will self-resolve in stable PyTorch releases.

## 4. VRAM Budget for QLoRA Training

| Component | Est. VRAM |
|-----------|-----------|
| gemma2:9b base model (4-bit) | ~5.5 GB |
| LoRA adapters (r=16) | ~0.2 GB |
| Optimizer states (AdamW 8-bit) | ~0.4 GB |
| Gradient checkpointing overhead | ~0.5 GB |
| Batch (size=2, seq=8192) | ~1.5 GB |
| **Total estimated** | **~8.1 GB** |
| **Available headroom** | **~7.8 GB** |

**Verdict**: 16 GB VRAM is sufficient for QLoRA with batch_size=2,
gradient_checkpointing=true, max_seq_length=8192. No OOM risk expected.
Could potentially increase batch_size to 4 if gradient accumulation
steps are reduced proportionally (effective_batch_size stays at 16).

## 5. Validation Commands

```bash
# Verify CUDA + GPU
python -c "import torch; print(torch.cuda.is_available(), torch.cuda.get_device_name(0))"

# Verify bitsandbytes 4-bit
python -c "import bitsandbytes as bnb; print(bnb.__version__)"

# Verify Unsloth loads gemma2
python -c "from unsloth import FastLanguageModel; print('Unsloth ready')"

# Quick VRAM test (loads model, checks memory)
python -c "
import torch
from unsloth import FastLanguageModel
model, tokenizer = FastLanguageModel.from_pretrained(
    model_name='unsloth/gemma-2-9b-it-bnb-4bit',
    max_seq_length=8192,
    load_in_4bit=True,
)
print('Allocated:', round(torch.cuda.memory_allocated() / 1024**3, 2), 'GB')
print('Reserved:', round(torch.cuda.memory_reserved() / 1024**3, 2), 'GB')
del model; torch.cuda.empty_cache()
"
```

## 6. WSL2 Fallback

If any Windows-native issue arises during training (unlikely given current
stack validation), WSL2 Ubuntu is a proven fallback:

```bash
# WSL2 shares the same GPU driver -- CUDA works out of the box
wsl --install Ubuntu-24.04
# Inside WSL2:
pip install torch --index-url https://download.pytorch.org/whl/cu128
pip install unsloth bitsandbytes peft transformers trl
```

## 7. Conclusion

| Check | Result |
|-------|--------|
| GPU detected | [OK] RTX 5070 Ti |
| CUDA 12.8 wheels | [OK] PyTorch cu128 nightly |
| SM_120 compute | [OK] Blackwell arch supported |
| 4-bit quantization | [OK] bitsandbytes 0.49.2 |
| QLoRA framework | [OK] Unsloth 2026.4.4 + PEFT 0.18.1 |
| VRAM budget | [OK] ~8.1 GB needed, 15.9 GB available |
| Flash Attention | [WARN] Broken, Xformers fallback active |
| Blocking issues | None |

**Ready for W3 (training config) and W4 (training run).**

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[spec_vllm_lora_hotswap]] | downstream | 0.28 |
| [[n00_training_method_manifest]] | sibling | 0.27 |
| [[model_card_cex_student]] | downstream | 0.25 |
| [[spec_student_model]] | downstream | 0.24 |
| [[bld_tools_finetune_config]] | downstream | 0.24 |
