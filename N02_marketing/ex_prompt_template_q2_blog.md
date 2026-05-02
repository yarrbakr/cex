---
id: ex_prompt_template_q2_blog
kind: prompt_template
pillar: P03
title: "Example Prompt Template: Q2 Blog Format"
version: 1.1.0
created: 2026-04-16
updated: 2026-05-02
author: n02_marketing
domain: q2_content_pipeline
quality: null
brand_placeholders:
  - BRAND_NAME
  - BRAND_VOICE
  - BRAND_TONE
  - BRAND_AUDIENCE
  - BRAND_CONTENT_THEMES
  - BRAND_DOMAIN
tags: [prompt_template, blog, editorial, q2, n02]
tldr: "Reusable long-form prompt for weekly Q2 blog production with strong brand adaptation."
8f: "F6_produce"
keywords: [brand voice, editorial goal, seo title, meta description, slug, cta, conversion objective, education objective]
density_score: 0.91
related:
  - ex_prompt_template_q2_instagram
  - ex_prompt_template_product_qa
  - p03_sp_brand_nucleus
  - ex_agent_brand_persona_chat
  - ex_prompt_template_media_kit_copy
---

# Prompt

```text
Write a blog article for {{BRAND_NAME}} in a voice defined as {{BRAND_VOICE}}.

Audience:
{{BRAND_AUDIENCE}}

Audience-segment voice variant (pick ONE before drafting -- see brand_voice_templates.md):
{{VOICE_VARIANT}}   # one of: founder | developer | vp | marketer | skeptic

Theme pool:
{{BRAND_CONTENT_THEMES}}

Topic:
{{TOPIC}}

Target outcome:
{{EDITORIAL_GOAL}}

Requirements:
1. open with a concrete tension a reader is paying for right now
   (NOT a generic question -- a specific cost, deadline, or decision they face this week)
2. teach something useful before selling -- if the reader stops at paragraph three,
   they should still walk away with one applicable insight
3. include one brand-relevant recommendation only when the article has earned the right
   to make it (i.e. the prior sections proved competence on the same topic)
4. include SEO title (<= 60 chars), meta description (140-155 chars), URL slug
   (3-5 words, dash-separated), and CTA matching {{VOICE_VARIANT}}
5. route readers to {{BRAND_DOMAIN}} only when the destination matches their next
   logical step -- never to a generic homepage

Forbidden across all variants:
- "leverage" (verb), "unlock", "best-in-class", "world-class", "next-level",
  "AI-powered" without naming the model, generic emoji in body copy,
  any superlative without a citation or measurement.

Output:
- SEO package (title / meta / slug)
- outline (H2 + 1-line H3 structure)
- article (full draft, voice-variant aligned)
- CTA block (3 variants of CTA copy + matching button labels)
- post-publish A/B test recommendation (which element to test first)
```

## New Brand Variables

- `EDITORIAL_GOAL`: the conversion or education objective for the article.
- `VOICE_VARIANT`: one of `founder | developer | vp | marketer | skeptic`. Picked
  by the editor before the prompt runs -- never inferred by the LLM. See
  `brand_voice_templates.md` Voice Diff Matrix for the per-variant constraints
  (sentence length, proof type, CTA pressure, forbidden words).

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[ex_prompt_template_q2_instagram]] | sibling | 0.23 |
| [[ex_prompt_template_product_qa]] | sibling | 0.21 |
| [[p03_sp_brand_nucleus]] | related | 0.20 |
| [[ex_agent_brand_persona_chat]] | upstream | 0.19 |
| [[ex_prompt_template_media_kit_copy]] | sibling | 0.18 |
