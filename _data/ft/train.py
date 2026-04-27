"""
cex-student QLoRA training script.

Usage:
    python _data/ft/train.py --config _data/ft/config_qlora.yaml
    python _data/ft/train.py --config _data/ft/config_qlora.yaml --dry-run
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
    parser = argparse.ArgumentParser(description="QLoRA fine-tuning for cex-student")
    parser.add_argument(
        "--config",
        type=str,
        default="_data/ft/config_qlora.yaml",
        help="Path to QLoRA config YAML",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Load model and dataset, print stats, skip training",
    )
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
    report_to = cfg["training"].get("report_to", "tensorboard")
    try:
        import wandb
        wandb.init(project="cex-student", name="qlora-gemma2-9b", reinit=True)
        print("[OK] wandb initialized")
        return "wandb"
    except (ImportError, Exception):
        print("[i] wandb not available, using tensorboard")
        return "tensorboard"


def load_model(cfg):
    from unsloth import FastLanguageModel

    model, tokenizer = FastLanguageModel.from_pretrained(
        model_name=cfg["base_model"],
        max_seq_length=cfg["training"]["max_seq_length"],
        load_in_4bit=True,
        dtype=None,
    )
    print_vram("after model load")

    lora_cfg = cfg["lora"]
    model = FastLanguageModel.get_peft_model(
        model,
        r=lora_cfg["r"],
        lora_alpha=lora_cfg["alpha"],
        lora_dropout=lora_cfg["dropout"],
        target_modules=lora_cfg["target_modules"],
        bias=lora_cfg["bias"],
        use_gradient_checkpointing="unsloth",
        random_state=cfg["training"]["seed"],
    )
    print_vram("after LoRA attach")
    print(
        f"[OK] Model loaded: r={lora_cfg['r']}, alpha={lora_cfg['alpha']}, "
        f"targets={len(lora_cfg['target_modules'])} modules"
    )
    return model, tokenizer


def apply_chat_template(tokenizer):
    from unsloth.chat_templates import get_chat_template
    tokenizer = get_chat_template(tokenizer, chat_template="gemma")
    print("[OK] gemma chat template applied")
    return tokenizer


def load_dataset(cfg, tokenizer):
    from datasets import load_dataset as hf_load

    train_path = cfg["dataset"]["train_path"]
    eval_path = cfg["dataset"]["eval_path"]

    ds_train = hf_load("json", data_files=train_path, split="train")
    ds_eval = hf_load("json", data_files=eval_path, split="train")

    def format_to_gemma(example):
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

    ds_train = ds_train.map(format_to_gemma, remove_columns=ds_train.column_names)
    ds_eval = ds_eval.map(format_to_gemma, remove_columns=ds_eval.column_names)

    print(f"[OK] Dataset loaded: {len(ds_train)} train, {len(ds_eval)} eval")

    lengths = [len(tokenizer.encode(t["text"])) for t in ds_train.select(range(min(100, len(ds_train))))]
    avg_len = sum(lengths) / len(lengths)
    max_len = max(lengths)
    print(f"[i] Token stats (sample 100): avg={avg_len:.0f}, max={max_len}")

    return ds_train, ds_eval


def train(model, tokenizer, ds_train, ds_eval, cfg):
    from trl import SFTTrainer
    from transformers import TrainingArguments
    from transformers import EarlyStoppingCallback

    t_cfg = cfg["training"]
    log_dir = cfg.get("output", {}).get("log_dir", "_data/ft/logs/")
    os.makedirs(log_dir, exist_ok=True)
    adapter_dir = cfg.get("output", {}).get(
        "adapter_path", "_data/ft/adapters/cex-student-qlora/"
    )
    os.makedirs(adapter_dir, exist_ok=True)

    report_to = setup_logging(cfg)

    training_args = TrainingArguments(
        output_dir=adapter_dir,
        num_train_epochs=t_cfg["epochs"],
        per_device_train_batch_size=t_cfg["batch_size"],
        per_device_eval_batch_size=t_cfg["batch_size"],
        gradient_accumulation_steps=t_cfg["gradient_accumulation_steps"],
        learning_rate=t_cfg["learning_rate"],
        lr_scheduler_type=t_cfg["lr_scheduler"],
        warmup_ratio=t_cfg["warmup_ratio"],
        weight_decay=t_cfg["weight_decay"],
        fp16=t_cfg["fp16"],
        bf16=t_cfg["bf16"],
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
        gradient_checkpointing=t_cfg["gradient_checkpointing"],
        greater_is_better=False,
    )

    trainer = SFTTrainer(
        model=model,
        tokenizer=tokenizer,
        train_dataset=ds_train,
        eval_dataset=ds_eval,
        args=training_args,
        callbacks=[EarlyStoppingCallback(
            early_stopping_patience=t_cfg.get("early_stopping_patience", 3)
        )],
    )

    print(f"\n{'=' * 60}")
    print("TRAINING START")
    print(f"  Epochs: {t_cfg['epochs']}")
    print(f"  Batch: {t_cfg['batch_size']} x {t_cfg['gradient_accumulation_steps']} "
          f"= {t_cfg['effective_batch_size']} effective")
    print(f"  LR: {t_cfg['learning_rate']}, scheduler: {t_cfg['lr_scheduler']}")
    print(f"  Max seq: {t_cfg['max_seq_length']}")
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


def export_gguf(model, tokenizer, cfg):
    export_cfg = cfg.get("export", {})
    if not export_cfg.get("merge_adapter", True):
        print("[i] GGUF export disabled in config")
        return

    output_dir = export_cfg.get("output_dir", "_data/ft/adapters/")
    quant_method = export_cfg.get("quantization_method", "q4_k_m")
    os.makedirs(output_dir, exist_ok=True)

    print(f"\n[i] Exporting GGUF ({quant_method}) to {output_dir} ...")
    print_vram("before GGUF export")

    model.save_pretrained_gguf(
        output_dir,
        tokenizer,
        quantization_method=quant_method,
    )

    print_vram("after GGUF export")

    gguf_name = cfg.get("output", {}).get("gguf_filename", "cex-student-Q4_K_M.gguf")
    gguf_path = os.path.join(output_dir, gguf_name)
    if os.path.exists(gguf_path):
        size_gb = os.path.getsize(gguf_path) / 1024**3
        print(f"[OK] GGUF exported: {gguf_path} ({size_gb:.2f} GB)")
    else:
        candidates = [f for f in os.listdir(output_dir) if f.endswith(".gguf")]
        if candidates:
            print(f"[OK] GGUF exported: {candidates}")
        else:
            print("[WARN] GGUF file not found after export")


def print_summary(result, elapsed, ds_train, ds_eval, cfg):
    print(f"\n{'=' * 60}")
    print("TRAINING SUMMARY")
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

    model, tokenizer = load_model(cfg)
    tokenizer = apply_chat_template(tokenizer)
    ds_train, ds_eval = load_dataset(cfg, tokenizer)

    if args.dry_run:
        print("\n[i] Dry run complete. Skipping training.")
        print(f"  Model params (trainable): {model.print_trainable_parameters()}")
        return

    result, elapsed = train(model, tokenizer, ds_train, ds_eval, cfg)
    print_summary(result, elapsed, ds_train, ds_eval, cfg)
    export_gguf(model, tokenizer, cfg)

    print("\n[OK] Training pipeline complete.")
    print("[i] Next: W4 overnight run, then W5 eval + Ollama registration")


if __name__ == "__main__":
    main()
