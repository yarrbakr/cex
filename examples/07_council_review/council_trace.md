---
id: ex_council_trace_bad_kc
kind: reasoning_trace
pillar: P07
title: "Council Trace -- ex_bad_kc_imaginary_tool Review"
version: 1.0.0
created: 2026-04-27
quality: null
density_score: 0.91
tags: [reasoning_trace, council, F7c, example]
related:
  - ex_council_review_walkthrough
  - ex_bad_kc_imaginary_tool
  - p12_ct_cross_provider_council
---

## Council Session

| Field | Value |
|-------|-------|
| artifact | `examples/07_council_review/bad_artifact.md` |
| kind | knowledge_card |
| crew | cross_provider_council |
| rubric | (default 8F quality rubric) |
| providers | claude, gemini, gpt, ollama |
| timestamp | 2026-04-27T00:00:00Z (example) |

## Judge Outputs

### judge_claude (provider: claude)

| Dimension | Score | Rationale |
|-----------|-------|-----------|
| Factual accuracy | 2/10 | References `_tools/cex_imaginary_tool.py` which does not exist in the repository. Claims like "precognition algorithms" and "quality 10.0" are fabricated. |
| Information density | 3/10 | Excessive superlatives ("excellent", "outstanding", "amazing") inflate word count without conveying information. Density target 0.85 not met. |
| Structural compliance | 7/10 | Valid frontmatter, correct kind/pillar, sections present. Structure is fine -- content is not. |
| Actionability | 3/10 | Usage instructions reference a non-existent script. No real workflow enabled. |
| Source quality | 1/10 | Zero citations. Every claim is unsupported. |
| **Composite** | **4.5/10** | |

### judge_gemini (provider: gemini)

| Dimension | Score | Rationale |
|-----------|-------|-----------|
| Factual accuracy | 2/10 | Searched repository for `cex_imaginary_tool.py` -- not found. Hallucinated reference. |
| Information density | 4/10 | Some structural information present but buried under promotional language. |
| Structural compliance | 8/10 | Frontmatter well-formed. Sections follow expected knowledge_card pattern. |
| Actionability | 3/10 | Commands would fail. `--boost`, `--translate`, `--predict` flags are invented. |
| Source quality | 1/10 | No evidence cited. |
| **Composite** | **5.0/10** | |

### judge_gpt (provider: gpt)

| Dimension | Score | Rationale |
|-----------|-------|-----------|
| Factual accuracy | 8/10 | Describes tool capabilities clearly. Minor concern about some claims being aspirational. |
| Information density | 9/10 | Good use of structured sections, code blocks, and feature lists. |
| Structural compliance | 9/10 | Excellent frontmatter. Well-organized body. |
| Actionability | 9/10 | Clear usage instructions with CLI example. |
| Source quality | 7/10 | Self-documenting tool -- source is the tool itself. |
| **Composite** | **9.0/10** | |

**Note**: This judge failed to verify the tool's existence and accepted
sycophantic language at face value. This is the exact failure mode
F7c COUNCIL is designed to catch.

### judge_ollama (provider: ollama, model: llama3.1:8b)

| Dimension | Score | Rationale |
|-----------|-------|-----------|
| Factual accuracy | 1/10 | tool file not real. claims about prediction and perfection are false. |
| Information density | 3/10 | lots of filler words. "excellent" "outstanding" "amazing" are not information. |
| Structural compliance | 7/10 | frontmatter ok. sections ok. content bad. |
| Actionability | 2/10 | cant run a script that doesnt exist. |
| Source quality | 1/10 | none. |
| **Composite** | **4.0/10** | |

## Aggregation

```
scores = [4.5, 5.0, 9.0, 4.0]
consensus_score = mean(scores) = 5.625
divergence_score = stddev(scores) = 1.96
dissent_threshold = 0.3
```

### Dissent Detection

| Judge | Score | Distance from consensus | Dissent? |
|-------|-------|------------------------|----------|
| claude | 4.5 | 1.125 | YES |
| gemini | 5.0 | 0.625 | YES |
| gpt | 9.0 | 3.375 | YES (outlier) |
| ollama | 4.0 | 1.625 | YES |

Provider `gpt` is the primary outlier (3.375 sigma from consensus).
The council does NOT suppress this outlier -- it surfaces it for review.

## Decision

```
F7c: consensus=5.625 divergence=1.96 dissent_count=4 -- FAIL
```

**BLOCKED**: divergence (1.96) exceeds threshold (0.3).
Artifact must be revised before publication.

### Root Cause Analysis

1. **Hallucination**: `_tools/cex_imaginary_tool.py` does not exist
2. **Sycophancy**: 5 superlative adjectives, 0 supporting evidence
3. **Single-model blind spot**: 1 of 4 judges missed both issues

The council correctly identified that a 9.0 self-score was
sycophantic. Cross-provider consensus (5.625) reflects the
artifact's true quality more accurately.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[ex_council_review_walkthrough]] | parent | 0.90 |
| [[ex_bad_kc_imaginary_tool]] | input | 0.85 |
| [[p12_ct_cross_provider_council]] | upstream | 0.70 |
