---
id: ex_prompt_template_media_kit_copy
kind: prompt_template
pillar: P03
title: "Example Prompt Template: Media Kit Copy"
version: 1.0.0
created: 2026-04-16
updated: 2026-04-16
author: n02_marketing
domain: media_kit_generator
quality: 8.7
brand_placeholders:
  - BRAND_NAME
  - BRAND_VOICE
  - BRAND_TONE
  - BRAND_AUDIENCE
  - BRAND_DOMAIN
tags: [prompt_template, media-kit, sales-enablement, n02]
tldr: "Prompt for generating a compact media kit with copy blocks, proof points, and asset requirements."
8f: "F6_produce"
keywords: [media kit, headline options, audience fit, proof points, partnership angles, cta, landing-page modules, sales decks, creator outreach]
density_score: 0.9
related:
  - bld_collaboration_landing_page
  - n00_landing_page_manifest
  - bld_tools_landing_page
  - ex_prompt_template_q2_instagram
  - bld_output_template_landing_page
---

# Prompt

```text
Generate a media kit for {{BRAND_NAME}}.

Voice:
{{BRAND_VOICE}}

Tone:
{{BRAND_TONE}}

Audience:
{{BRAND_AUDIENCE}}

Offer details:
{{OFFER_DETAILS}}

Include:
- one-line description
- three headline options
- audience fit
- proof points
- partnership angles
- CTA and destination on {{BRAND_DOMAIN}}
- list of visuals needed

Keep the final package compact enough for sales decks, creator outreach, and landing-page modules.
```

## New Brand Variables

- `OFFER_DETAILS`: structured summary of the product, service, or campaign being packaged.

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_collaboration_landing_page]] | downstream | 0.25 |
| [[n00_landing_page_manifest]] | downstream | 0.23 |
| [[bld_tools_landing_page]] | downstream | 0.23 |
| [[ex_prompt_template_q2_instagram]] | sibling | 0.22 |
| [[bld_output_template_landing_page]] | downstream | 0.22 |
