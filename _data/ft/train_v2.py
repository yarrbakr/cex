"""
cex-student QLoRA training script v2 -- standard transformers + PEFT (no Unsloth).

Root cause of v1 failure: Unsloth FastLanguageModel produces corrupt forward
passes on RTX 5070 Ti / transformers 5.5 / torch 2.12. Base model loss through
Unsloth: ~22 (catastrophic). Through standard transformers: ~2.7 (correct).

Usage:
    python _data/ft/train_v2.py --config _data/ft/config_qlora.yaml
    python _data/ft/train_v2.py --config _data/ft/config_qlora.yaml --dry-run
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path

import torch
import yaml


def parse_args():
    parser = argparse.ArgumentParser(description="QLoRA fine-tuning v2 (no Unsloth)")
    parser.add_argument(
        "--config", type=str, default="_data/ft/config_qlora.yaml",
        help="Path to QLoRA config YAML",
    )
    parser.add_argument("--dry-run", action="store_true", help="Skip training")
    return parser.parse_args()


def load_config(path):
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def print_vram(label):
    if torch.cuda.is_available():
        alloc = torch.cuda.memory_allocated() / 1024**3
        reserved = torch.cuda.memory_reserved() / 1024**3
        print(f"[VRAM] {label}: allocated={alloc:.2f}GB reserved={reserved:.2f}GB")


def setup_logging(cfg):
    try:
        import wandb
        wandb.init(project="cex-student", name="qlora-v2-gemma2-9b", reinit=True)
        print("[OK] wandb initialized")
        return "wandb"
    except (ImportError, Exception):
        print("[i] wandb not available, using tensorboard")
        return "tensorboard"


def load_model(cfg):
    from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
    from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training

    q_cfg = cfg["quantization"]
    bnb_config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_quant_type=q_cfg["quant_type"],
        bnb_4bit_compute_dtype=torch.bfloat16,
        bnb_4bit_use_double_quant=q_cfg["double_quant"],
    )

    base_model_id = cfg["base_model"]

    print(f"[i] Loading base model: {base_model_id}")
    model = AutoModelForCausalLM.from_pretrained(
        base_model_id,
        quantization_config=bnb_config,
        device_map="auto",
        torch_dtype=torch.bfloat16,
        attn_implementation="eager",
    )
    tokenizer = AutoTokenizer.from_pretrained(base_model_id)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
    print_vram("after model load")

    model = prepare_model_for_kbit_training(model)

    lora_cfg = cfg["lora"]
    peft_config = LoraConfig(
        r=lora_cfg["r"],
        lora_alpha=lora_cfg["alpha"],
        lora_dropout=lora_cfg["dropout"],
        target_modules=lora_cfg["target_modules"],
        bias=lora_cfg["bias"],
        task_type="CAUSAL_LM",
    )
    model = get_peft_model(model, peft_config)
    print_vram("after LoRA attach")
    model.print_trainable_parameters()
    return model, tokenizer


def load_dataset(cfg, tokenizer):
    from datasets import load_dataset as hf_load

    train_path = cfg["dataset"]["train_path"]
    eval_path = cfg["dataset"]["eval_path"]

    ds_train = hf_load("json", data_files=train_path, split="train")
    ds_eval = hf_load("json", data_files=eval_path, split="train")

    def format_to_chat(example):
        user_content = example["instruction"]
        if example.get("input", ""):
            user_content = user_content + "\n" + example["input"]
        messages = [
            {"role": "user", "content": user_content},
            {"role": "assistant", "content": example["output"]},
        ]
        return {"text": tokenizer.apply_chat_template(
            messages, tokenize=False, add_generation_prompt=False
        )}

    ds_train = ds_train.map(format_to_chat, remove_columns=ds_train.column_names)
    ds_eval = ds_eval.map(format_to_chat, remove_columns=ds_eval.column_names)

    print(f"[OK] Dataset loaded: {len(ds_train)} train, {len(ds_eval)} eval")

    sample = ds_train.select(range(min(100, len(ds_train))))
    lengths = [len(tokenizer.encode(t["text"])) for t in sample]
    avg_len = sum(lengths) / len(lengths)
    max_len = max(lengths)
    print(f"[i] Token stats (sample 100): avg={avg_len:.0f}, max={max_len}")

    return ds_train, ds_eval


def train(model, tokenizer, ds_train, ds_eval, cfg):
    from trl import SFTTrainer, SFTConfig
    from transformers import EarlyStoppingCallback

    t_cfg = cfg["training"]
    log_dir = cfg.get("output", {}).get("log_dir", "_data/ft/logs/")
    os.makedirs(log_dir, exist_ok=True)
    adapter_dir = cfg.get("output", {}).get(
        "adapter_path", "_data/ft/adapters/cex-student-qlora-v2/"
    )
    os.makedirs(adapter_dir, exist_ok=True)

    report_to = setup_logging(cfg)

    batch_size = t_cfg["batch_size"]
    grad_accum = t_cfg["gradient_accumulation_steps"]

    training_args = SFTConfig(
        output_dir=adapter_dir,
        num_train_epochs=t_cfg["epochs"],
        per_device_train_batch_size=batch_size,
        per_device_eval_batch_size=batch_size,
        gradient_accumulation_steps=grad_accum,
        learning_rate=t_cfg["learning_rate"],
        lr_scheduler_type=t_cfg["lr_scheduler"],
        warmup_ratio=t_cfg["warmup_ratio"],
        weight_decay=t_cfg["weight_decay"],
        fp16=False,
        bf16=True,
        optim=t_cfg["optim"],
        seed=t_cfg["seed"],
        save_strategy=t_cfg["save_strategy"],
        save_steps=t_cfg["save_steps"],
        save_total_limit=t_cfg["save_total_limit"],
        load_best_model_at_end=t_cfg["load_best_model_at_end"],
        metric_for_best_model=t_cfg["metric_for_best_model"],
        eval_strategy=t_cfg["evaluation_strategy"],
        eval_steps=t_cfg["eval_steps"],
        logging_steps=t_cfg.get("logging_steps", 10),
        logging_dir=log_dir,
        report_to=report_to,
        gradient_checkpointing=True,
        gradient_checkpointing_kwargs={"use_reentrant": False},
        greater_is_better=False,
        max_grad_norm=1.0,
        dataloader_pin_memory=True,
        remove_unused_columns=True,
        max_length=t_cfg["max_seq_length"],
        dataset_text_field="text",
        packing=False,
    )

    trainer = SFTTrainer(
        model=model,
        processing_class=tokenizer,
        train_dataset=ds_train,
        eval_dataset=ds_eval,
        args=training_args,
        callbacks=[EarlyStoppingCallback(
            early_stopping_patience=t_cfg.get("early_stopping_patience", 3)
        )],
    )

    eff_batch = batch_size * grad_accum
    total_steps = (len(ds_train) * t_cfg["epochs"]) // eff_batch
    print(f"\n{'=' * 60}")
    print("TRAINING START (v2 -- no Unsloth)")
    print(f"  Epochs: {t_cfg['epochs']}")
    print(f"  Batch: {batch_size} x {grad_accum} = {eff_batch} effective")
    print(f"  LR: {t_cfg['learning_rate']}, scheduler: {t_cfg['lr_scheduler']}")
    print(f"  Max seq: {t_cfg['max_seq_length']}")
    print(f"  Estimated steps: {total_steps}")
    print(f"  Adapter output: {adapter_dir}")
    print(f"{'=' * 60}\n")

    print_vram("before training")
    t0 = time.time()
    result = trainer.train()
    elapsed = time.time() - t0
    print_vram("after training")

    model.save_pretrained(adapter_dir)
    tokenizer.save_pretrained(adapter_dir)
    print(f"\n[OK] Adapter saved to {adapter_dir}")

    return result, elapsed


def merge_and_export(model, tokenizer, cfg):
    from peft import PeftModel

    export_cfg = cfg.get("export", {})
    if not export_cfg.get("merge_adapter", True):
        print("[i] Merge/export disabled in config")
        return

    output_dir = export_cfg.get("output_dir", "_data/ft/adapters/")
    os.makedirs(output_dir, exist_ok=True)

    print("\n[i] Merging LoRA adapter into base model...")
    merged = model.merge_and_unload()
    print_vram("after merge")

    merged_dir = os.path.join(output_dir, "cex-student-merged-v2")
    os.makedirs(merged_dir, exist_ok=True)
    merged.save_pretrained(merged_dir, safe_serialization=True)
    tokenizer.save_pretrained(merged_dir)
    print(f"[OK] Merged model saved to {merged_dir}")

    total_size = sum(
        os.path.getsize(os.path.join(merged_dir, f))
        for f in os.listdir(merged_dir) if f.endswith(".safetensors")
    )
    print(f"[i] Merged safetensors size: {total_size / 1024**3:.2f} GB")
    print("[i] Next: convert to GGUF with convert_hf_to_gguf.py, then ollama create")


def print_summary(result, elapsed, ds_train, ds_eval, cfg):
    print(f"\n{'=' * 60}")
    print("TRAINING SUMMARY (v2)")
    print(f"{'=' * 60}")
    print(f"  Train samples:  {len(ds_train)}")
    print(f"  Eval samples:   {len(ds_eval)}")
    print(f"  Epochs:         {cfg['training']['epochs']}")
    print(f"  Total steps:    {result.global_step}")
    print(f"  Train loss:     {result.training_loss:.4f}")
    print(f"  Wall time:      {elapsed / 60:.1f} min")

    if torch.cuda.is_available():
        peak = torch.cuda.max_memory_allocated() / 1024**3
        print(f"  Peak VRAM:      {peak:.2f} GB")

    print(f"{'=' * 60}")


def main():
    args = parse_args()
    cfg = load_config(args.config)

    print(f"[i] Config: {args.config}")
    print(f"[i] Base model: {cfg['base_model']}")
    print(f"[i] GPU: {torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU'}")
    print(f"[i] CUDA available: {torch.cuda.is_available()}")
    print(f"[i] Framework: standard transformers + PEFT (NO Unsloth)")

    # VRAM pre-flight check (DP4: prevent OOM before expensive model load)
    if torch.cuda.is_available():
        vram_gb = torch.cuda.get_device_properties(0).total_mem / 1024**3
        min_vram_gb = cfg.get("min_vram_gb", 12.0)
        print(f"[i] VRAM: {vram_gb:.1f}GB available, {min_vram_gb:.0f}GB minimum")
        if vram_gb < min_vram_gb:
            print(f"[WARN] Insufficient VRAM ({vram_gb:.1f}GB < {min_vram_gb:.0f}GB).")
            print("[WARN] QLoRA training requires ~12GB VRAM for gemma2:9b.")
            print("[WARN] Options: use cloud training (Colab/RunPod) or reduce batch_size.")
            if not args.dry_run:
                print("[FAIL] Aborting. Use --dry-run to skip this check.")
                sys.exit(1)
    else:
        print("[WARN] No CUDA GPU detected. Training will be extremely slow on CPU.")
        if not args.dry_run:
            print("[FAIL] GPU required for QLoRA. Use --dry-run to skip this check.")
            sys.exit(1)

    model, tokenizer = load_model(cfg)
    ds_train, ds_eval = load_dataset(cfg, tokenizer)

    if args.dry_run:
        print("\n[i] Dry run complete. Skipping training.")
        return

    result, elapsed = train(model, tokenizer, ds_train, ds_eval, cfg)
    print_summary(result, elapsed, ds_train, ds_eval, cfg)
    merge_and_export(model, tokenizer, cfg)

    print("\n[OK] Training pipeline v2 complete.")


if __name__ == "__main__":
    main()
