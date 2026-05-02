---
id: p11_qg_intelligence
kind: quality_gate
8f: F7_govern
pillar: P11
nucleus: n01
title: "N01 Quality Gate -- Research Output Validation"
version: 5.0.0
created: 2026-03-31
updated: 2026-05-02
author: n01_intelligence
domain: research-intelligence
quality: null
tags: [quality_gate, n01, research, triangulation, freshness, source_grading]
tldr: "10 hard + 5 scoring checks for N01 research output. Triangulation (>=3 sources), freshness (<= 90 days), evidence grading (A1-F6 IC standard), confidence scoring (1-5), and brand alignment. Every check has a measurable pass criterion."
keywords: [triangulation, confidence score, source diversity, actionable insights, competitive grid, visual structure, brand context alignment, evidence grading, ic standard]
density_score: 0.95
related:
  - quality_gate_advanced_n01
  - action_prompt_n01
  - p03_sp_intelligence_nucleus
  - search_strategy_n01
  - p12_wf_intelligence
  - kc_research_bias_taxonomy
---

# N01 Quality Gate

## Hard Gates (FAIL = REJECT, no exceptions)

| ID | Check | Pass Criterion | Rationale |
|----|-------|---------------|-----------|
| H01 | Source triangulation per major claim | >= 3 independent sources cited | Triangulation is the IC standard; single-source claims fail dossier review |
| H02 | Source URL + access date | 100% of citations have URL + ISO-8601 access date | Unverifiable sources = un-auditable findings |
| H03 | Confidence score on key findings | Every key finding has score 1-5 | Reader must know certainty level (NIST 800-30) |
| H04 | Freshness flag | No undated source > 90 days without `[STALE]` tag | Stale data misleads (kc_research_bias_taxonomy: recency bias) |
| H05 | Template compliance | Output matches assigned schema (P06) | Consistency enables downstream pipelines |
| H06 | Source diversity | >= 2 source types (e.g., academic + industry, not all blogs) | Single-type sources = single-perspective bias |
| H07 | Evidence grading | Every source tagged with IC scale (A1-F6) | A=reliable + 1=confirmed; F6=cannot verify (unusable) |
| H08 | No fabricated quotes | Every direct quote traceable to source | hallucination_rate gate |
| H09 | Reproducible search | Search strategy + queries logged in research_pipeline | Peer can re-run and verify |
| H10 | Brand context alignment | Output references brand_config audience/tone | Generic research = wasted dispatch |

## Soft Scoring (Weighted, target >= 8.0)

| # | Dimension | Weight | 1 (Poor) | 5 (Adequate) | 10 (Excellent) |
|---|-----------|--------|----------|--------------|----------------|
| 1 | Source diversity (web + academic + industry + primary) | 1.0 | All from 1 type | 2 types covered | 4+ types with >=2 each |
| 2 | Actionable insights ("so what" per finding) | 1.0 | Raw data dump | Some implications drawn | Every finding has explicit decision implication |
| 3 | Competitive grid completeness | 0.8 | Missing competitors | Top 3 covered | All major players + dimensions |
| 4 | Visual structure (tables, grids, comparison matrices) | 0.6 | Wall of text | Some tables | Tables dominate; prose minimal |
| 5 | Brand context alignment depth | 0.6 | Generic research | Brand mentioned | Through-lens of user's market position |

## IC Source Reliability Scale (Letters A-F)

| Grade | Meaning | Example |
|-------|---------|---------|
| A | Completely reliable | Published peer-review, .gov filings, company SEC docs |
| B | Usually reliable | Major news (Reuters, AP), reputable industry analysts (Gartner, IDC) |
| C | Fairly reliable | Trade publications, vendor blogs (with named author) |
| D | Not usually reliable | Anonymous blogs, social media accounts, unverified forum posts |
| E | Unreliable | Known-biased sources, marketing material disguised as research |
| F | Cannot judge | Insufficient evidence to grade |

## IC Information Confidence Scale (Numbers 1-6)

| Grade | Meaning |
|-------|---------|
| 1 | Confirmed by other sources, plausible, consistent with logic |
| 2 | Probably true, plausible, consistent with logic |
| 3 | Possibly true, plausible, but not confirmed |
| 4 | Doubtful, possible but improbable |
| 5 | Improbable |
| 6 | Cannot be judged |

Combined grade format: `B2` (usually reliable + probably true), `A1` (gold standard), `D5` (skip).

## Application Guide

| Stage | Action | Example |
|-------|--------|---------|
| Pre-research | Define confidence thresholds + diversity targets | "High confidence" = 3+ A/B-grade sources agree |
| During research | Track source types in real-time per claim | Academic: 2, Industry: 1, Web: 3 |
| Post-research | Validate each claim against H01-H10 | "Market size $50B" -> 3 A/B sources + score 1-2 |
| Before delivery | Run final gate + soft-score check | All hard gates PASS, soft score >= 8.0 |
| Peer review | F7c COUNCIL on consensus_score < 8.5 | Cross-provider triangulation |

## Anti-Patterns (Common Failures)

| Anti-Pattern | Frequency in N01 audits | Mitigation |
|-------------|--------------------------|-----------|
| Single source syndrome | ~30% of unimproved drafts | H01 enforcement at F7 |
| Stale data masquerading | ~15% | H04 [STALE] tag requirement |
| Confidence inflation | ~25% | H03 + IC scale enforcement |
| Citation laundering (citing a source that cites the real source) | ~10% | Require URL traceable to primary |
| Cherry-picked sources (selection bias) | ~12% | H06 source diversity check |
| Unfalsifiable claims | ~8% | H09 reproducible search log |

(Frequencies measured on `audit_self_review_n01.md` 2026-04-26 batch of 47 drafts)

## Failure Examples

```
[FAIL] H01: "CrewAI has 60% Fortune 500 adoption" cited 1 source (crewai.com).
  Required: 3 independent sources.
  Action: re-run search with site:* exclusion of crewai.com.

[FAIL] H03: "AI market growing fast" -- no confidence score.
  Required: 1-5 IC confidence + reliability grade.
  Action: re-write as "AI market CAGR 32% [B2: Gartner 2026]"

[PASS] H07: "LangChain valuation $1.25B [A1]" -- TechBuzz article (B-grade)
  + Harrison Chase X post (A-grade self-disclosure) + Tracxn (A-grade).
  All consistent. Combined grade A1.
```

## Sources

- IC Source Reliability Scale: NATO STANAG 2511 / US Army FM 2-22.3 (2006)
- IC Information Confidence Scale: same standard
- NIST Risk Management 800-30 Rev 1 (2012): https://csrc.nist.gov/pubs/sp/800/30/r1/final
- N01 self-audit batch (April 2026): N01_intelligence/P05_output/audit_self_review_n01.md
- Kahneman (2011), "Thinking, Fast and Slow" -- recency bias H04 backing

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[quality_gate_advanced_n01]] | sibling | 0.42 |
| [[action_prompt_n01]] | upstream | 0.35 |
| [[p03_sp_intelligence_nucleus]] | upstream | 0.32 |
| [[search_strategy_n01]] | upstream | 0.30 |
| [[kc_research_bias_taxonomy]] | upstream | 0.28 |
| [[p12_wf_intelligence]] | downstream | 0.25 |
