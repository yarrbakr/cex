"""W5 Eval Runner: compare cex-student vs base gemma2:9b on CEX tasks.

Metrics:
  1. Frontmatter presence (has valid YAML frontmatter block)
  2. Kind accuracy (output mentions correct kind)
  3. Pillar accuracy (output mentions correct pillar)
  4. quality:null compliance (never self-scores)
  5. Structural density (frontmatter field count)
  6. Response rate (non-empty response)

Usage: python _data/ft/eval_runner.py [--samples N] [--model MODEL]
"""
import argparse
import json
import random
import re
import sys
import time

import requests
import yaml


OLLAMA_URL = "http://localhost:11434/api/chat"
MODELS = ["cex-student", "gemma2:9b"]


def load_eval_data(path, n_samples):
    with open(path, "r", encoding="utf-8") as f:
        data = [json.loads(line) for line in f if line.strip()]
    if n_samples and n_samples < len(data):
        random.seed(42)
        data = random.sample(data, n_samples)
    return data


def build_prompt(example):
    instruction = example.get("instruction", "")
    inp = example.get("input", "")
    if inp:
        return f"{instruction}\n\n{inp}"
    return instruction


def query_model(model, prompt, timeout=120):
    try:
        resp = requests.post(OLLAMA_URL, json={
            "model": model,
            "messages": [{"role": "user", "content": prompt}],
            "stream": False,
            "options": {"temperature": 0.3, "num_predict": 500},
        }, timeout=timeout)
        data = resp.json()
        content = data.get("message", {}).get("content", "")
        eval_count = data.get("eval_count", 0)
        return content, eval_count
    except Exception as e:
        return f"ERROR: {e}", 0


def extract_frontmatter(text):
    match = re.search(r"^---\s*\n(.*?)\n---", text, re.DOTALL | re.MULTILINE)
    if not match:
        return None
    try:
        return yaml.safe_load(match.group(1))
    except yaml.YAMLError:
        return None


def score_response(response, example):
    scores = {}
    expected_kind = example.get("kind", "")
    expected_pillar = example.get("pillar", "")

    # 1. Non-empty response
    scores["response"] = 1.0 if len(response.strip()) > 10 else 0.0

    # 2. Frontmatter presence
    fm = extract_frontmatter(response)
    scores["frontmatter"] = 1.0 if fm else 0.0

    # 3. Kind accuracy
    if fm and isinstance(fm, dict):
        scores["kind_match"] = 1.0 if fm.get("kind", "") == expected_kind else 0.0
    else:
        scores["kind_match"] = 1.0 if expected_kind in response.lower() else 0.0

    # 4. Pillar accuracy
    if fm and isinstance(fm, dict):
        pillar_val = str(fm.get("pillar", ""))
        scores["pillar_match"] = 1.0 if pillar_val.upper() == expected_pillar.upper() else 0.0
    else:
        scores["pillar_match"] = 1.0 if expected_pillar.upper() in response.upper() else 0.0

    # 5. quality:null compliance
    if fm and isinstance(fm, dict):
        q = fm.get("quality")
        scores["quality_null"] = 1.0 if q is None else 0.0
    else:
        scores["quality_null"] = 0.5  # no frontmatter to check

    # 6. Structural density (field count in frontmatter)
    if fm and isinstance(fm, dict):
        scores["field_count"] = min(len(fm) / 10.0, 1.0)
    else:
        scores["field_count"] = 0.0

    return scores


def run_eval(eval_data, models):
    results = {m: [] for m in models}
    total = len(eval_data)

    for i, example in enumerate(eval_data):
        prompt = build_prompt(example)
        kind = example.get("kind", "?")
        sys.stdout.write(f"\r  [{i+1}/{total}] kind={kind[:20]}...")
        sys.stdout.flush()

        for model in models:
            response, tokens = query_model(model, prompt)
            scores = score_response(response, example)
            scores["tokens"] = tokens
            results[model].append(scores)

    print()
    return results


def print_results(results, models):
    metrics = ["response", "frontmatter", "kind_match", "pillar_match", "quality_null", "field_count"]
    metric_labels = {
        "response": "Response rate",
        "frontmatter": "Frontmatter present",
        "kind_match": "Kind accuracy",
        "pillar_match": "Pillar accuracy",
        "quality_null": "quality:null compliance",
        "field_count": "Structural density",
    }

    print("\n" + "=" * 65)
    print(f"{'Metric':<25} ", end="")
    for m in models:
        print(f"{m:>18} ", end="")
    print(f"{'Delta':>10}")
    print("-" * 65)

    all_avgs = {}
    for metric in metrics:
        avgs = {}
        for model in models:
            vals = [r[metric] for r in results[model]]
            avgs[model] = sum(vals) / len(vals) if vals else 0
        all_avgs[metric] = avgs

        label = metric_labels.get(metric, metric)
        print(f"{label:<25} ", end="")
        for m in models:
            print(f"{avgs[m]:>17.1%} ", end="")
        if len(models) == 2:
            delta = avgs[models[0]] - avgs[models[1]]
            sign = "+" if delta > 0 else ""
            print(f"{sign}{delta:>9.1%}", end="")
        print()

    # Avg tokens
    print("-" * 65)
    print(f"{'Avg tokens/response':<25} ", end="")
    for m in models:
        avg_tok = sum(r["tokens"] for r in results[m]) / len(results[m])
        print(f"{avg_tok:>17.0f} ", end="")
    print()
    print(f"{'Samples evaluated':<25} ", end="")
    for m in models:
        print(f"{len(results[m]):>17} ", end="")
    print()
    print("=" * 65)

    return all_avgs


def main():
    parser = argparse.ArgumentParser(description="CEX student model eval")
    parser.add_argument("--samples", type=int, default=30, help="Number of eval samples")
    parser.add_argument("--model", type=str, default=None, help="Single model to eval")
    parser.add_argument("--eval-path", type=str, default="_data/ft/cex_student_eval.jsonl")
    args = parser.parse_args()

    models = [args.model] if args.model else MODELS

    print(f"[i] Loading eval data from {args.eval_path}")
    eval_data = load_eval_data(args.eval_path, args.samples)
    print(f"[i] Evaluating {len(eval_data)} samples across {len(models)} model(s)")
    print(f"[i] Models: {', '.join(models)}")
    print()

    t0 = time.time()
    results = run_eval(eval_data, models)
    elapsed = time.time() - t0

    all_avgs = print_results(results, models)

    print(f"\n[i] Total eval time: {elapsed:.0f}s ({elapsed/len(eval_data)/len(models):.1f}s per sample per model)")

    # Save raw results
    out_path = "_data/ft/eval_results.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump({
            "models": models,
            "samples": len(eval_data),
            "metrics": {m: {k: sum(r[k] for r in results[m])/len(results[m]) for k in results[m][0]} for m in models},
            "elapsed_seconds": elapsed,
        }, f, indent=2)
    print(f"[i] Results saved to {out_path}")


if __name__ == "__main__":
    main()
