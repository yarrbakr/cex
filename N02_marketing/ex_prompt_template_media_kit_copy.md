---
id: ex_prompt_template_media_kit_copy
kind: prompt_template
pillar: P03
title: "Example Prompt Template: Media Kit Copy"
version: 1.1.0
created: 2026-04-16
updated: 2026-05-02
author: n02_marketing
domain: media_kit_generator
quality: null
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

Audience-segment voice variant the kit will land into:
{{VOICE_VARIANT}}   # one of: founder | developer | vp | marketer | skeptic
                    # the same kit cannot read identically to all five

Offer details:
{{OFFER_DETAILS}}

Include:
- one-line description (15 words max -- if it does not fit, the offer is fuzzy)
- three headline options, each labeled by angle (authority / provocation / aspiration)
- audience fit (who this is for AND who it is explicitly NOT for -- both required)
- proof points: minimum 3, each with a NUMBER and a SOURCE (named customer, public
  benchmark, dated case study). No "trusted by leading brands" filler.
- partnership angles (3 specific ways a partner can co-market this offer)
- CTA matching {{VOICE_VARIANT}} (book / view / read / try -- match the audience pressure)
- destination URL on {{BRAND_DOMAIN}} (NOT the homepage -- the specific landing page
  for this offer; if it does not exist, flag it as a missing asset)
- list of visuals needed (logo lockup, product screenshot, founder headshot,
  named-customer quote card -- specify file format and dimensions)

Compactness rule:
Final package fits on ONE printed sheet (or one PDF page below 200 KB) for cold
email. The expanded version (with full case studies) lives in a second document
linked from the one-pager. Sales reps will skip anything longer.
```

## New Brand Variables

- `OFFER_DETAILS`: structured summary of the product, service, or campaign being
  packaged. Required fields: name, one-line value, primary metric of success,
  current pricing, last-quarter usage volume, named reference customer.
- `VOICE_VARIANT`: one of `founder | developer | vp | marketer | skeptic`. The
  reader of the media kit determines this -- a press kit for a tech blog uses
  `developer`; a kit for a co-marketing agency uses `marketer`; a kit for a
  prospect's procurement team uses `vp`.

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_collaboration_landing_page]] | downstream | 0.25 |
| [[n00_landing_page_manifest]] | downstream | 0.23 |
| [[bld_tools_landing_page]] | downstream | 0.23 |
| [[ex_prompt_template_q2_instagram]] | sibling | 0.22 |
| [[bld_output_template_landing_page]] | downstream | 0.22 |
