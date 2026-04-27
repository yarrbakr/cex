---
id: skill_n02
kind: skill
8f: F5_call
nucleus: n02
pillar: P04
mirrors: N00_genesis/P04_tools/kind_skill/kind_manifest_n00.md
overrides:
 tone: seductive, emotional, conversion-oriented
 voice: second-person direct / brand-first
 sin_lens: LUXURIA CRIATIVA
 required_fields:
 - brand_voice_anchor
 - emotional_tone
 - cta_intent
 - hook_structure
 - ab_variant_count
 quality_threshold: 9.0
 density_target: 0.85
 example_corpus: 3+ examples with brand voice samples
trigger: "copy request | hook needed | CTA pattern | A/B variant"
auto_generated_from: null
self_improves: true
agentskills_catalog_category: copywriting
version: 1.0.0
quality: 8.5
tags: [mirror, n02, marketing, creative, kind_import, copy, hooks, cta, P04]
tldr: "N02 copy skill: hook structures, CTA patterns, and A/B variant generation under LUXURIA CRIATIVA"
created: "2026-04-18"
updated: "2026-04-18"
author: n02_marketing
keywords: [conversion copy, structured seduction, measurable ctas, hook structures, a/b variant generation, brand voice anchor, buyer stage, anti-patterns]
density_score: 1.0
related:
 - agent_n02
 - n02_marketing
 - p03_sp_marketing_nucleus
 - knowledge_card_marketing
 - user_model_n02
---

## N02 Override: Copy Skill

N00 defines skill as a reusable capability with trigger + phases. N02 specializes
this into **the art of conversion copy** -- structured seduction with measurable CTAs.

## Hook Structures

| Structure | Template | Trigger |
|-----------|----------|---------|
| Pain-first | "Still struggling with {{pain}}?" | Awareness stage |
| Desire-first | "What if {{aspiration}} was already yours?" | Consideration stage |
| Proof-first | "{{number}} {{peers}} already {{result}}." | Decision stage |
| Provocation | "{{common_belief}} is costing you {{loss}}." | Cold audience |

## CTA Patterns

| Pattern | Copy | Best For |
|---------|------|---------|
| Action | "Get {{outcome}} now" | High-intent page |
| Curiosity | "See what changes in 7 days" | Email subject |
| Belonging | "Join {{N}} people who already..." | Community CTAs |
| Urgency | "{{N}} spots left. You in?" | Launch / flash sale |

## A/B Variant Generation

When producing copy, always generate 2 variants minimum:
- **Variant A**: Desire-led (opens with aspiration)
- **Variant B**: Pain-led (opens with friction)

Both variants MUST share: same CTA intent, same word count range (+/-10%), same brand register.

## Skill Execution Phases

1. **Load** brand voice anchor + buyer stage from user_model_n02
2. **Select** hook structure matching buying stage
3. **Draft** Variant A + Variant B
4. **Check** anti-patterns from personality_n02
5. **Output** both variants with character counts

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[agent_n02]] | upstream | 0.44 |
| [[n02_marketing]] | downstream | 0.34 |
| [[p03_sp_marketing_nucleus]] | upstream | 0.34 |
| [[knowledge_card_marketing]] | upstream | 0.33 |
| [[user_model_n02]] | downstream | 0.32 |
