---
id: support
kind: context_doc
pillar: P11
nucleus: N04
title: "Getting Help with CEXAI"
quality: null
created: "2026-05-02"
sin_lens: knowledge_gluttony
tags: [support, help, channels, governance, oss]
related:
  - p01_faq_cex_common_questions
  - kc_seeding_playbook
  - spec_opensource_release_v1
---

# Support

CEXAI is solo-built and pre-1.0. This page maps your question to the fastest channel and tells you what response time to expect.

## Quick triage table

| Question type | Best channel | Expected response |
|---------------|--------------|-------------------|
| "How do I do X?" / design question | GitHub Discussions | 1-3 business days from maintainer; community may answer faster |
| "I think I found a bug" | GitHub Issue (template: `bug_report`) | Triaged within 1 week |
| "Can CEXAI add Y?" | GitHub Issue (template: `feature_request`) | Triaged within 1 week; see ROADMAP.md for priority signals |
| "I want to contribute a knowledge_card" | GitHub Issue (template: `knowledge_card`) | Triaged within 1 week |
| "I want to add a new builder/kind" | GitHub Issue (template: `new_builder`) | Triaged within 1 week; review prioritized for kinds that compose with existing pillars |
| Real-time chat / show-and-tell | Discord | No SLA; community-driven |
| Security vulnerability | Email + GitHub Private Reporting | 5 business days acknowledgment (see `SECURITY.md`) |
| Doc typo / small fix | Pull Request directly | Merged faster than any issue (target: 24-72h) |

## Channels

### GitHub Discussions

- For: design questions, "how do I do X", show-and-tell, comparison threads (vs LangChain/CrewAI/etc).
- Response: 1-3 business days from maintainer; community may answer faster.
- Link: <https://github.com/GatoaoCubo/cex/discussions>

### GitHub Issues

- For: bugs, feature requests, doc errors, knowledge_card contributions, new builder proposals.
- Use the templates in `.github/ISSUE_TEMPLATE/`: `bug_report`, `feature_request`, `knowledge_card`, `new_builder`, plus `config.yml` defaults.
- Triaged within 1 week.
- Link: <https://github.com/GatoaoCubo/cex/issues>

### Discord

- For: real-time chat, quick questions, community discussion, pairing on a CEXAI build.
- Link: `<DISCORD_INVITE_URL_PLACEHOLDER -- maintainer fills in once server is provisioned>`
- No SLA; community-driven.

### Security

- For: vulnerabilities only. Do NOT open a public issue.
- See `SECURITY.md` for the private reporting channel (`cexai@gatoaocubo3.com` + GitHub Security Advisories).
- Acknowledgment within 5 business days.

### Pull Requests

- For: code, docs, knowledge_cards, builder additions, vocabulary extensions.
- A working PR with `python _tools/cex_doctor.py` returning 0 FAIL ships faster than any issue.
- Link: <https://github.com/GatoaoCubo/cex/pulls>

## Maintainer commitment

CEXAI is solo-built (maintainer: [@GatoaoCubo](https://github.com/GatoaoCubo)) and pre-1.0. The maintainer commits to:

- **1 PR review per week minimum** (typically faster, but never longer than 7 days)
- **1 release per month minimum** (patch or minor; see `CHANGELOG.md` cadence: 3 releases in the last 5 days)
- **Public response to every Discussion within 1 week**
- **Acknowledgment of security reports within 5 business days**

These are floors, not ceilings. Sponsors get priority over the floor (see ROADMAP.md "How to influence priority").

## What is NOT supported (be honest)

- **Custom integrations.** We publish patterns (`docs/integrations.md` catalogs 65 today) and the 301-kind taxonomy. Bespoke wiring for your stack is a sponsorship engagement, not a free support request.
- **Production deployment consulting.** CEXAI runs on your repo + your model keys. Architecting your production rollout (k8s, secrets, observability) is out of scope for community support. Sponsor for that.
- **Migration FROM other frameworks.** We welcome community-contributed migration playbooks (LangChain -> CEXAI, CrewAI -> CEXAI, etc.) as PRs against `docs/`. The maintainer will not author them solo.
- **Vendor-specific debugging.** "My OpenAI key returns 429" or "Anthropic billing question" go to the vendor, not us. We help where the issue is in CEXAI's wiring of those vendors.
- **Private feature branches.** All work happens on `main`. We do not maintain private forks for individual users.

## Sponsorship

See `.github/FUNDING.yml`. Three channels currently active:

- **GitHub Sponsors**: `GatoaoCubo`
- **Ko-fi**: `cexai`
- **Polar**: <https://polar.sh/cexai>

Sponsorship accelerates priority on YOUR feature requests + earns a badge on `README.md`. Tiers and benefits are documented inline on each platform.

## Before opening an issue or discussion

Quick checks that resolve ~70% of incoming questions:

1. Search existing issues + discussions (the question may already be answered).
2. Read `docs/faq.md` -- canonical FAQ consolidated 2026-05-02.
3. Read `QUICKSTART.md` if you are within the first 60 seconds of using CEXAI.
4. Run `python _tools/cex_doctor.py` and include its output in the report.
5. Run `python _tools/cex_setup_validator.py` if your environment seems off.

If the answer is not in those, file the issue with the doctor + validator output attached. That single attachment cuts triage time in half.
