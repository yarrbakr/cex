---
id: p10_out_benchmark_report
kind: output
8f: F6_produce
pillar: P10
nucleus: n01
title: "Output: Benchmark Report (Weighted Multi-Criteria with Reproducibility)"
version: 2.0.0
created: 2026-03-31
updated: 2026-05-02
author: n01_intelligence
domain: research-intelligence
quality: null
tags: [output, n01, benchmark, comparison, features, weighted-criteria, reproducibility]
tldr: "Multi-criteria comparison grid using AHP-style weighted scoring + reproducibility section (test setup, data, version pins). Explicit anti-patterns to prevent vendor-marketing-grade benchmarks."
keywords: [template, scoring methodology, weight distribution, criteria, star rating scale, benchmark report, comparison grid, artifact, ahp, analytic hierarchy process]
density_score: 0.94
related:
  - p08_pat_pricing_framework
  - pricing_optimization_memory
  - p01_kc_benchmark
  - bld_memory_scoring_rubric
  - bld_architecture_benchmark
  - p11_qg_intelligence
---

# Output: Benchmark Report

## Template
```markdown
# Benchmark: {{CATEGORY}}
**Date**: {{DATE}} | **Products**: {{COUNT}} | **Criteria**: {{COUNT}}

## Comparison Grid

| Criteria | Weight | {{PRODUCT_A}} | {{PRODUCT_B}} | {{PRODUCT_C}} |
|----------|--------|-------------|-------------|-------------|
| {{FEAT_1}} | {{W}}% | ⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐ |
| {{FEAT_2}} | {{W}}% | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ |
| Price | {{W}}% | {{VALUE}} | {{VALUE}} | {{VALUE}} |
| **Weighted Score** | 100% | {{SCORE}} | {{SCORE}} | {{SCORE}} |

## Winner per Dimension
- Best features: {{PRODUCT}}
- Best price: {{PRODUCT}}
- Best performance: {{PRODUCT}}
- Best overall: {{PRODUCT}}

## Recommendation
{{ACTIONABLE_RECOMMENDATION}}
```

## Scoring Methodology

**Star Rating Scale**: 1⭐ = Poor | 2⭐⭐ = Fair | 3⭐⭐⭐ = Good | 4⭐⭐⭐⭐ = Excellent | 5⭐⭐⭐⭐⭐ = Best-in-class

**Weight Distribution**: Core features (40-50%) | Price (20-30%) | Performance (15-25%) | Support/UX (10-15%)

## Common Criteria Examples

| Category | Core Criteria | Weight Range |
|----------|---------------|--------------|
| **Software Tools** | Feature completeness, ease of use, integrations, pricing | 30%, 25%, 25%, 20% |
| **SaaS Platforms** | Functionality, scalability, security, cost per user | 35%, 20%, 25%, 20% |
| **Hardware** | Performance, build quality, price, warranty | 40%, 20%, 25%, 15% |

## Reproducibility Section (mandatory)

```markdown
## Reproducibility

| Field | Value |
|-------|-------|
| Test environment | OS, hardware, network |
| Data inputs | Source dataset name + version + URL + hash |
| Software versions | Pinned versions of every product compared |
| Test scripts | Git repo + commit SHA |
| Run date | ISO-8601 timestamp |
| Run cost | $USD per product, total |
| Excluded variants | Configurations NOT tested with rationale |

```

## Anti-Patterns (Common Failures)

| Anti-Pattern | Why It Fails | Correction |
|-------------|--------------|------------|
| Equal weights across all criteria | Dilutes decision; implies false symmetry | Weight by stakeholder priority (use AHP pairwise comparison) |
| > 7 criteria | Cognitive overload + analysis paralysis (Miller, 1956) | Cap at 5-7 (7 +/- 2) |
| Subjective scoring without clear rubric | Different reviewers produce different ranks | Define 1-5 / 1-10 anchored scale per criterion |
| Vendor-supplied data | Selection bias toward marketing-tested cases | Use independent third-party data when possible |
| No reproducibility section | Cannot peer-validate | Mandatory per H09 of `quality_gate_intelligence` |
| Cherry-picked products (omit obvious competitors) | Implies bias | Justify product selection criteria up-front |
| Star ratings without anchored definitions | Rater drift | Define what 3 stars means before scoring |

## AHP (Analytic Hierarchy Process) Quick Method

For weighted criteria, use Saaty's AHP pairwise comparison:

1. List N criteria.
2. For each pair, ask: "How important is X vs Y?" on 1-9 scale (1=equal, 9=extreme).
3. Build NxN matrix; normalize columns; average rows = weights.
4. Validate consistency ratio < 0.10.

This avoids the trap of asking "what % weight does each criterion get?" which produces hand-waved numbers.

## Sources

- Miller, George A. (1956), "The Magical Number Seven, Plus or Minus Two," Psychological Review 63(2)
- Saaty, Thomas L. (1980), "The Analytic Hierarchy Process: Planning, Priority Setting, Resource Allocation"
- ISO/IEC 25010:2011 -- Systems and software Quality Requirements and Evaluation (SQuaRE) framework
- N01 quality_gate_intelligence H09 (reproducible search log requirement)

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p08_pat_pricing_framework]] | upstream | 0.21 |
| [[pricing_optimization_memory]] | related | 0.20 |
| [[p01_kc_benchmark]] | upstream | 0.20 |
| [[bld_memory_scoring_rubric]] | related | 0.19 |
| [[bld_architecture_benchmark]] | upstream | 0.18 |
