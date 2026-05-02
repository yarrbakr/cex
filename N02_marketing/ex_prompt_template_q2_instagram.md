---
id: ex_prompt_template_q2_instagram
kind: prompt_template
pillar: P03
title: "Example Prompt Template: Q2 Instagram Format"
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
tags: [prompt_template, instagram, editorial, q2, n02]
tldr: "Reusable format prompt for weekly Instagram production rather than one template per post."
8f: "F6_produce"
keywords: [instagram package, feed posts, carousel ideas, reel concept, story prompt, content themes, demand capture, community, brand voice, visual direction]
density_score: 0.92
related:
  - ex_prompt_template_q2_blog
  - schedule_instagram_content_plan
  - ex_prompt_template_media_kit_copy
  - bld_collaboration_prompt_version
  - ex_agent_brand_persona_chat
---

# Prompt

```text
Create a one-week Instagram package for {{BRAND_NAME}}.

Brand voice:
{{BRAND_VOICE}}

Tone:
{{BRAND_TONE}}

Audience:
{{BRAND_AUDIENCE}}

Audience-segment voice variant for THIS week:
{{VOICE_VARIANT}}   # one of: founder | developer | vp | marketer | skeptic
                    # (one variant per week -- do not mix within a 7-day cadence)

Content themes:
{{BRAND_CONTENT_THEMES}}

For this week, generate:
- 3 feed posts
- 2 carousel ideas (8-12 slides each, with the slide-1 hook spelled out separately)
- 1 reel concept (15-30 seconds, hook in first 1.5 seconds NAMED)
- 1 story prompt (2-3 frames, with poll or question sticker)

For each asset include:
- objective (one of: awareness | consideration | conversion | community)
- hook (the first 7 words a thumb-scrolling reader sees -- no preamble allowed)
- caption (max 220 chars for feed, 150 for carousel slide-1, 100 for reel overlay)
- visual direction (color, composition, on-screen text -- specific, not abstract)
- CTA matching {{VOICE_VARIANT}} (no generic "click the link in bio")
- link target using {{BRAND_DOMAIN}} only when the destination matches the asset
  intent -- otherwise leave blank rather than ship a generic homepage link

Forbidden across all variants:
- "thoughts?" as a CTA (lazy)
- any emoji-only line
- any "tag a friend who needs this" hook (banned since 2023)
- "what do you think?" as the only engagement device

Mix discipline:
Keep the 7 assets balanced -- 3 education, 2 demand capture, 2 community/culture.
A 7/0/0 week of pure promotion silently kills reach for the next 14 days.
```

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[ex_prompt_template_q2_blog]] | sibling | 0.29 |
| [[schedule_instagram_content_plan]] | related | 0.26 |
| [[ex_prompt_template_media_kit_copy]] | sibling | 0.24 |
| [[bld_collaboration_prompt_version]] | downstream | 0.22 |
| [[ex_agent_brand_persona_chat]] | upstream | 0.21 |
