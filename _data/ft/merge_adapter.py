"""Merge LoRA adapter into base model and dequantize to bf16 for GGUF conversion.

Pipeline: load 4-bit base -> apply LoRA -> merge -> dequantize to bf16 -> save
Handles transformers 5.5.0 revert_weight_conversion bug via monkey-patch.

Usage: python _data/ft/merge_adapter.py
"""
import gc
import os
import torch
import yaml


def patch_weight_conversion():
    """Monkey-patch the broken revert_weight_conversion in transformers 5.5.0."""
    try:
        import transformers.core_model_loading as cml
        original = cml.revert_weight_conversion
        def safe_revert(model, state_dict, **kwargs):
            try:
                return original(model, state_dict, **kwargs)
            except NotImplementedError:
                print("[WARN] revert_weight_conversion NotImplementedError -- skipping (transformers 5.5.0 bug)")
                return state_dict
        cml.revert_weight_conversion = safe_revert
    except (ImportError, AttributeError):
        pass


def main():
    patch_weight_conversion()

    cfg_path = os.path.join(os.path.dirname(__file__), "config_qlora.yaml")
    with open(cfg_path, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)

    base_model_id = cfg.get("base_model", "unsloth/gemma-2-9b-it-bnb-4bit")
    adapter_dir = cfg["export"]["adapter_dir"]
    output_dir = os.path.join(cfg["export"]["output_dir"], "cex-student-merged-v2")

    print(f"[i] Base model: {base_model_id}")
    print(f"[i] Adapter:    {adapter_dir}")
    print(f"[i] Output:     {output_dir}")

    from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig

    bnb_config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_use_double_quant=True,
        bnb_4bit_compute_dtype=torch.bfloat16,
    )

    print("[i] Loading base model (4-bit on GPU)...")
    model = AutoModelForCausalLM.from_pretrained(
        base_model_id,
        quantization_config=bnb_config,
        device_map="auto",
        torch_dtype=torch.bfloat16,
        attn_implementation="eager",
    )

    tokenizer = AutoTokenizer.from_pretrained(base_model_id)

    from peft import PeftModel
    print("[i] Loading LoRA adapter...")
    model = PeftModel.from_pretrained(model, adapter_dir)

    print("[i] Merging adapter into base model...")
    merged = model.merge_and_unload()

    if torch.cuda.is_available():
        alloc = torch.cuda.memory_allocated() / 1024**3
        print(f"[i] VRAM after merge: {alloc:.2f} GB (still 4-bit)")

    print("[i] Dequantizing 4-bit weights to bf16 (moves to CPU)...")
    merged = merged.dequantize()
    merged = merged.cpu()
    merged = merged.to(torch.bfloat16)

    if torch.cuda.is_available():
        torch.cuda.empty_cache()
        gc.collect()
        alloc = torch.cuda.memory_allocated() / 1024**3
        print(f"[i] VRAM after dequant+CPU move: {alloc:.2f} GB")

    ram_gb = sum(p.nelement() * p.element_size() for p in merged.parameters()) / 1024**3
    print(f"[i] Model RAM usage: {ram_gb:.2f} GB (bf16)")

    os.makedirs(output_dir, exist_ok=True)

    print("[i] Saving dequantized model...")
    merged.save_pretrained(output_dir, safe_serialization=True)
    tokenizer.save_pretrained(output_dir)

    safetensors_files = [f for f in os.listdir(output_dir) if f.endswith(".safetensors")]
    total_size = sum(
        os.path.getsize(os.path.join(output_dir, f)) for f in safetensors_files
    )
    print(f"[OK] Merged+dequantized model saved to {output_dir}")
    print(f"[i] {len(safetensors_files)} safetensors file(s), total: {total_size / 1024**3:.2f} GB")
    print("[i] Next: convert_hf_to_gguf.py --outtype f16 -> ollama create --quantize q4_K_M")


if __name__ == "__main__":
    main()
