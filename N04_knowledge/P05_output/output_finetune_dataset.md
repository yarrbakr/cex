---
id: p10_out_finetune_dataset
kind: output
8f: F6_produce
pillar: P10
title: "Output: Fine-Tune Dataset"
version: 1.1.0
created: 2026-03-31
updated: "2026-05-02"
author: n07_orchestrator
domain: knowledge-management
quality: null
tags: [output, n04, fine-tuning, jsonl, ml, dataset, training, instruction-tuning]
tldr: "JSONL export for LLM fine-tuning: instruction/input/output triples derived from KCs. Quality + density filters; dedup; metadata header."
keywords: [fine-tune dataset, output triples from kcs, output, fine-tuning, jsonl, dataset, training, generation rules, usage guidelines, instruction-tuning, dpo, sft, completion-only]
density_score: null
related:
  - p11_fb_instruction
  - p11_fb_graph_rag_config
  - p11_fb_rag_source
  - p11_fb_input_schema
  - p11_fb_agentic_rag
  - export_format_contract
  - kc_structure_contract
  - quality_gate_knowledge
  - rag_source_knowledge
---

# Output: Fine-Tune Dataset

## Format: JSONL (Alpaca-style)
```json
{"instruction": "Explain chain-of-thought prompting for LLM agents", "input": "", "output": "Chain-of-Thought (CoT) elicits intermediate reasoning steps from LLMs..."}
{"instruction": "What is the self-healing pattern in agent systems?", "input": "", "output": "Self-healing: generate -> validate -> [fail] -> diagnose -> fix -> retry..."}
{"instruction": "When should you use RAG vs fine-tuning?", "input": "I have 200 domain-specific documents", "output": "RAG for dynamic data that changes. Fine-tuning for stable patterns..."}
```

## Format Variants

| Format | Schema | Best for |
|--------|--------|----------|
| Alpaca | `{instruction, input, output}` | SFT (supervised fine-tuning) |
| ChatML | `{messages: [{role, content}]}` | Multi-turn conversation models |
| Completion | `{prompt, completion}` | Base completion models (legacy) |
| DPO | `{prompt, chosen, rejected}` | Preference optimization |

CEX defaults to Alpaca; pass `--format chatml|completion|dpo` to switch.

## Generation Rules
- `instruction`: derived from KC `tldr` or `when_to_use`, phrased as question
- `input`: optional context from `keywords`
- `output`: compressed body (max 500 tokens)
- Filter: only KCs with density >= 0.85 and quality >= 8.0
- Dedup: no two entries with >80% output overlap (sequence matcher / minhash)
- Shuffle: random seed 42 for reproducibility
- Split: 90/10 train/eval by default; `--split 80/10/10` for train/val/test

## Quality Filters

| Filter | Default | Effect |
|--------|---------|--------|
| `min_density` | 0.85 | Skips low-density KCs |
| `min_quality` | 8.0 | Skips unscored / low-quality KCs |
| `max_output_tokens` | 500 | Truncates long bodies |
| `min_instruction_chars` | 30 | Skips trivially short instructions |
| `dedup_threshold` | 0.80 | Drops near-duplicates |
| `pillar_balance` | true | Stratifies sample by pillar |
| `kind_balance` | false | Optional kind-level stratification |

## Usage Guidelines

| When to use | When NOT to use |
|-------------|-----------------|
| Stable domain knowledge (patterns don't change) | Dynamic/frequently updated information |
| Need consistent formatting/style across responses | Small datasets (<100 examples) |
| Target model will be used repeatedly | One-off tasks |
| Have 500+ high-quality KC examples | Factual Q&A (use RAG instead) |

**Anti-patterns:**
- Including low-quality KCs (quality <8.0) dilutes training signal
- Duplicate instructions with minor variations (confuses model)
- Overly long outputs (>500 tokens) -- truncation issues
- Missing instruction diversity -- overfitting to question patterns
- Using all KCs without pillar stratification -- model overfits dominant pillar
- Skipping eval split -- no way to detect overfitting
- Mixing Alpaca + ChatML in same JSONL -- trainer crash

## Metadata Header
```json
{"_meta": {"source": "CEX P01_knowledge", "kc_count": 243, "generated": "2026-05-02", "avg_quality": 8.9, "pillar_distribution": {"P01": 0.42, "P02": 0.18, "P10": 0.15, "...": "..."}, "dedup_rate": 0.07}}
```

## Pipeline Integration

| Step | Tool | Output |
|------|------|--------|
| 1. Filter | `cex_export.py --format jsonl --min-quality 8.0` | filtered.jsonl |
| 2. Dedup | `cex_export.py --dedup --threshold 0.80` | dedup.jsonl |
| 3. Stratify | `cex_export.py --pillar-balance` | stratified.jsonl |
| 4. Split | `cex_export.py --split 90/10` | train.jsonl + eval.jsonl |
| 5. Validate | `jq -c . train.jsonl \| head` | per-line valid JSON |
| 6. Tokenize (preview) | tokenizer-specific | token count distribution |

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p11_fb_instruction]] | downstream | 0.30 |
| [[p11_fb_graph_rag_config]] | downstream | 0.25 |
| [[p11_fb_rag_source]] | downstream | 0.24 |
| [[p11_fb_input_schema]] | downstream | 0.23 |
| [[p11_fb_agentic_rag]] | downstream | 0.22 |
| [[export_format_contract]] | upstream | 0.50 |
| [[kc_structure_contract]] | upstream | 0.32 |
| [[quality_gate_knowledge]] | upstream | 0.30 |
| [[rag_source_knowledge]] | upstream | 0.30 |
