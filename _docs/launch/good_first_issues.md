---
id: good_first_issues
kind: github_issue_template
pillar: P11
nucleus: N05
title: "Launch-day Good First Issues (8 drafts for gh CLI)"
version: 1.0.0
created: "2026-05-02"
updated: "2026-05-02"
author: n05_operations
sin_lens: gating_wrath
quality: null
density_score: null
tags: [launch, contributors, good-first-issue, gh-cli, oss]
tldr: "8 good-first-issue drafts in a parseable format. N7 reads this file and opens each via gh issue create after the launch grid completes. Each issue is doable in 1-2 hours by someone new to the repo and references a real file path that exists today on main."
---

# Good first issues (N7 opens via gh CLI after grid)

> Format contract: each issue is delimited by `--- ISSUE N ---` markers.
> Fields: TITLE (one line), LABELS (comma-separated), BODY (multi-line, ends
> at the next delimiter). N7 parses this file with `awk` / `python` and opens
> each issue with `gh issue create --title "..." --label "..." --body "..."`.

> Every BODY ends with an `## Acceptance` checklist. PRs that do not satisfy
> the acceptance criteria WILL be closed without merge. No exceptions.

---
ISSUE 1
---
TITLE: Add a use-case entry for legal contract review to docs/use-cases.md
LABELS: good first issue, documentation, area:docs
BODY:
`docs/use-cases.md` currently has 14 use cases organized by domain (Knowledge & Research, Marketing & Copy, Engineering, etc.). Legal contract review is a natural fit for the N04 + N05 combo (knowledge gluttony + gating wrath) but no entry exists yet.

Add a new section under an appropriate domain heading, following the EXACT pattern used by entries 1-14:

- 1-paragraph description (what it does, who it is for)
- `**Kinds**:` line listing 3-5 kinds involved (e.g. `knowledge_card`, `compliance_checklist`, `validator`, `rbac_policy`)
- `**Nucleus**:` line naming the primary nucleus + sin lens
- `**Try it**:` line with a concrete `/build` or `/dispatch` command

Reference entries 1-14 in `docs/use-cases.md` for exact voice and density. Read 3 existing entries before writing yours.

## Acceptance
- [ ] New section in `docs/use-cases.md` matches the existing pattern byte-for-byte (same headings, same field order)
- [ ] All listed kinds exist in `.cex/kinds_meta.json`
- [ ] `python _tools/cex_doctor.py` reports 0 FAIL after the change
- [ ] PR description names the use case and the nucleus assignment

---
ISSUE 2
---
TITLE: Add an integration row for LangSmith to docs/integrations.md
LABELS: good first issue, documentation, area:docs
BODY:
`docs/integrations.md` catalogs every LLM provider, runtime, RAG primitive, tool, and observability hook CEXAI composes. LangSmith (langchain.com) is a popular observability + eval platform but has no row yet.

Add a row under the most appropriate section (likely "Observability / Tracing" or create the section if missing). Match the exact column structure of existing rows:

- Provider / tool name
- Reference column citing a real file path in this repo OR an honest `not yet wired` if the integration is documented as planned only

If LangSmith is not yet wired anywhere in the repo, add the row AND add a one-line stub to the most relevant boundary file (e.g. `archetypes/builders/api-client-builder/bld_model_api_client.md`) declaring it as a known target.

## Acceptance
- [ ] New row in `docs/integrations.md` follows the existing table format
- [ ] Reference column points to a real file path that exists today on `main`
- [ ] `python _tools/cex_doctor.py` reports 0 FAIL
- [ ] PR description links the LangSmith homepage AND quotes the row added

---
ISSUE 3
---
TITLE: Add --dry-run flag to _tools/cex_compile.py
LABELS: good first issue, code, area:tools
BODY:
`_tools/cex_compile.py` compiles `.md` artifacts to `.yaml` and currently writes output unconditionally. Add a `--dry-run` flag that:

- Performs the full parse + compile in memory
- Prints the path that WOULD be written + a 1-line summary (lines, kind, pillar)
- Does NOT touch the filesystem

Pattern to follow: `_tools/cex_decompose.py` already has a `--dry-run` flag. Mirror its argparse setup, its log line format, and its exit code (0 on success, non-zero on parse failure).

## Acceptance
- [ ] `python _tools/cex_compile.py path/to/artifact.md --dry-run` prints the planned target + summary and exits 0
- [ ] No file is created or modified when `--dry-run` is set (verify with `git status`)
- [ ] Existing behavior unchanged when `--dry-run` is omitted
- [ ] PR includes a before/after terminal capture in the description

---
ISSUE 4
---
TITLE: Fix typos and tighten wording in docs/glossary.md
LABELS: good first issue, documentation, area:docs
BODY:
`docs/glossary.md` is the canonical glossary referenced by `CLAUDE.md`. It needs a copy-edit pass for typos, missing punctuation, and any sentence that uses soft language (`may`, `should`, `consider`) where binary language fits better.

Scope: the glossary file ONLY. Do NOT rewrite definitions, do NOT change canonical term names, do NOT add or remove entries. This is a copy-edit pass.

If you find a definition that conflicts with `_docs/specs/spec_metaphor_dictionary.md`, FLAG it in the PR description but do NOT change it -- definition changes need maintainer review.

## Acceptance
- [ ] Diff is constrained to `docs/glossary.md` only
- [ ] Every change is a typo, punctuation, or wording tightening (no semantic change)
- [ ] PR description lists each change with the line number
- [ ] `python _tools/cex_doctor.py` reports 0 FAIL

---
ISSUE 5
---
TITLE: Add a 10th example -- examples/10_solo_to_grid_walkthrough/
LABELS: good first issue, examples, area:examples
BODY:
`examples/` currently has 9 numbered walkthroughs (`01_hello_agent` through `09_council_review`). A 10th walkthrough is missing: showing a contributor how a single solo build evolves into a 3-cell grid dispatch.

Create the directory `examples/10_solo_to_grid_walkthrough/` with at minimum:

- `README.md` -- 1-page narrative (what the user did first, what they did next, why)
- A copy of the solo handoff (`solo_handoff.md`)
- A copy of the grid mission file (`grid_mission.md`)
- A `compiled/` subdirectory with at least 1 sample artifact produced by the run

Pattern to follow: `examples/05_grid_mission/` is the closest sibling. Read its `README.md` first to match voice and structure.

## Acceptance
- [ ] New directory `examples/10_solo_to_grid_walkthrough/` with the files listed above
- [ ] README.md is between 200 and 600 words
- [ ] All file paths cited in the README resolve (no dead links)
- [ ] `python _tools/cex_doctor.py` reports 0 FAIL

---
ISSUE 6
---
TITLE: Add a sample artifact under examples/02_build_artifact/ for the prompt_template kind
LABELS: good first issue, examples, area:examples
BODY:
`examples/02_build_artifact/` walks a contributor through building one artifact end-to-end. Today it covers `knowledge_card`. A second sample covering `prompt_template` would show how the same flow handles a P03 kind.

Add ONE file: `examples/02_build_artifact/sample_prompt_template.md`.

Required:
- Valid frontmatter (`id`, `kind: prompt_template`, `pillar: P03`, `nucleus`, `quality: null`)
- Body 800-2000 bytes
- Cite the builder used: `archetypes/builders/prompt-template-builder/`
- Pick a domain that does not duplicate existing samples in `N00_genesis/P03_prompt/examples/`

Update `examples/02_build_artifact/README.md` with a single line linking the new sample under a "Samples" section (create the section if missing).

## Acceptance
- [ ] New file `examples/02_build_artifact/sample_prompt_template.md` exists
- [ ] `python _tools/cex_doctor.py` reports 0 FAIL on the new file
- [ ] README link resolves
- [ ] PR description names the domain chosen and why it does not overlap existing samples

---
ISSUE 7
---
TITLE: Write a knowledge card on prompt caching strategies
LABELS: good first issue, knowledge, area:kc
BODY:
The repo has 100+ knowledge cards under `N00_genesis/P01_knowledge/library/` and per-nucleus `P01_knowledge/` directories, but no `kc_prompt_caching_strategies.md` exists yet. Prompt caching is a major cost-reduction lever for any team using CEXAI on Claude.

Create ONE file: `N04_knowledge/P01_knowledge/kc_prompt_caching_strategies.md`.

Required:
- Frontmatter: `id: kc_prompt_caching_strategies`, `kind: knowledge_card`, `pillar: P01`, `nucleus: N04`, `quality: null`
- Body 2000-5000 bytes
- At least 5 sources cited (URLs OR file paths)
- 2026-current information (Anthropic prompt caching, OpenAI prompt caching, Gemini context caching)
- A "Trade-offs" section listing at least 3 trade-offs (cache hit ratio vs cache write cost, cold start latency, cache invalidation rules)

Pattern to follow: `N04_knowledge/P01_knowledge/` already has multiple KCs -- read 2-3 before writing yours.

## Acceptance
- [ ] New file at the path above
- [ ] `python _tools/cex_doctor.py` reports 0 FAIL
- [ ] All 5+ sources cited resolve (no dead links, no fabricated paths)
- [ ] Frontmatter includes `quality: null` (peer review will score, never self-score)

---
ISSUE 8
---
TITLE: Run cex_doctor on the examples/ subtree and file a report
LABELS: good first issue, audit, area:quality
BODY:
`python _tools/cex_doctor.py` runs across the whole repo by default. We want a focused audit of `examples/` only, captured as a markdown report under `_docs/audits/`.

Steps:

1. Run `python _tools/cex_doctor.py --scope examples/ > /tmp/examples_audit.txt` (use the `--scope` flag if it exists; if not, parse the full report and grep for `examples/`).
2. Summarize results: total artifacts, PASS / WARN / FAIL counts, and the top 5 most common issue types.
3. Save the summary as `_docs/audits/examples_audit_2026_05_<DD>.md` (replace `<DD>` with today's day).

Frontmatter required:
- `id: audit_examples_2026_05_<DD>`
- `kind: usage_report`
- `pillar: P11`
- `nucleus: N05`
- `quality: null`

The report MUST cite the exact `cex_doctor.py` version (`python _tools/cex_doctor.py --version` if available, else the git SHA at audit time).

## Acceptance
- [ ] New file `_docs/audits/examples_audit_2026_05_<DD>.md` exists
- [ ] Report cites command, scope, and exact tool version / SHA
- [ ] PR description includes the PASS / WARN / FAIL counts
- [ ] `python _tools/cex_doctor.py` (full repo) reports 0 FAIL after the new file lands

---

## Distribution rationale (8 distinct task types)

| # | Type | File touched | Skill needed |
|---|------|--------------|--------------|
| 1 | doc-only (use case) | `docs/use-cases.md` | markdown + domain knowledge |
| 2 | doc-only (integration) | `docs/integrations.md` | markdown + research |
| 3 | small code (CLI flag) | `_tools/cex_compile.py` | Python + argparse |
| 4 | small code (typo / wording) | `docs/glossary.md` | careful reading |
| 5 | example (new walkthrough) | `examples/10_*/` | narrative writing |
| 6 | example (new sample) | `examples/02_build_artifact/` | building one artifact |
| 7 | KC contribution | `N04_knowledge/P01_knowledge/kc_*.md` | research + writing |
| 8 | audit / report | `_docs/audits/examples_audit_*.md` | running tools + summarizing |

Each is independent. Each cites a real file path verified on `main` HEAD `a9effcf63`. Each is doable in 1-2 hours by a contributor new to the repo.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[launch_readiness_checklist]] | upstream-gate | 0.50 |
| [[p11_fb_github_issue_template]] | parent-pattern | 0.40 |
| [[p11_qg_quality_gate]] | upstream | 0.28 |
| [[p07_rt_8f_govern]] | governance | 0.25 |
