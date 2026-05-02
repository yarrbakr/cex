---
id: launch_readiness_checklist
kind: quality_gate
pillar: P11
nucleus: N05
title: "CEXAI Launch Readiness Checklist (HARD GATE)"
version: 1.0.0
created: "2026-05-02"
updated: "2026-05-02"
author: n05_operations
sin_lens: gating_wrath
quality: null
density_score: null
tags: [launch, gate, hard-gate, oss, blocking, readiness]
tldr: "Binary pass/fail gates that BLOCK the public CEXAI launch announcement. Each gate is non-negotiable. Failure on any single gate halts the launch. Soft language is forbidden in this artifact and in every comms draft it gates."
---

# Launch Readiness Checklist (HARD GATE)

> Each gate is BLOCKING. Failure on a single gate means the public launch
> announcement WILL NOT proceed. There is no soft fail. There is no partial
> credit. There is no "we will fix it later." The gate WILL pass or the
> launch WILL wait.
>
> Owner: N05 Operations (Gating Wrath). Override authority: none.

## How to use this gate

1. Run every gate top-to-bottom.
2. Tick the box only when the criterion is OBJECTIVELY met (file exists, command exits 0, link resolves).
3. If any box is unchecked at signoff time, the launch IS BLOCKED.
4. Record the GO decision in `_docs/launch/launch_signoff.md` with ISO timestamp + maintainer GitHub handle.

---

## 1. Repo metadata gates (MUST PASS)

- [ ] `LICENSE` file present at repo root (MIT, verified content)
- [ ] `README.md` hero section contains a runnable code snippet visible in the first screen (no scroll)
- [ ] `CONTRIBUTING.md` present with quickstart for new contributors (clone -> install -> first build)
- [ ] `CODE_OF_CONDUCT.md` present (Contributor Covenant or equivalent)
- [ ] `SECURITY.md` present with vulnerability reporting channel + response SLA
- [ ] `CHANGELOG.md` present with most recent version entry dated today or earlier
- [ ] `ROADMAP.md` present at repo root (authored by N04 in this same mission)
- [ ] `SUPPORT.md` present at repo root (authored by N04 in this same mission)

## 2. Quality gates (MUST PASS)

- [ ] `python _tools/cex_doctor.py` reports 0 FAIL on `main`
- [ ] `python _tools/cex_n07_self_audit.py` reports 13 / 0 / 0 (PASS / WARN / FAIL)
- [ ] `python _tools/cex_oss_audit.py --no-wikilinks` reports 0 BLOCKERs
- [ ] All 9 GitHub Actions workflows green on `main` HEAD: `ci.yml`, `claude_learn.yml`, `cron_evolve.yml`, `cron_hygiene.yml`, `cron_sync.yml`, `cron_taxonomy.yml`, `eval_student.yml`, `quality.yml`, `release.yml`
- [ ] Zero `SECRETS_DETECTED` warnings (`gitleaks detect --source . --no-git`)
- [ ] Zero non-ASCII bytes in `.py`, `.ps1`, `.sh`, `.cmd`, `.bat` (`python _tools/cex_sanitize.py --check --scope _tools/`)

## 3. Distribution gates (MUST PASS)

- [ ] `github.com/GatoaoCubo/cex` is publicly accessible (anonymous `git clone https://github.com/GatoaoCubo/cex.git` succeeds from a fresh shell with no credentials)
- [ ] At least 1 demo GIF, screencast, or asciinema embedded in `README.md`
- [ ] At least 5 issues OPEN with the `good first issue` label (drafted in `_docs/launch/good_first_issues.md`, opened by N7 via `gh issue create`)
- [ ] One welcome issue PINNED on the repo (link to CONTRIBUTING + Discord)
- [ ] Discord invite link verified working (HTTP 200, not expired) in BOTH `README.md` and `SUPPORT.md`

## 4. Comms gates (MUST PASS)

- [ ] Show HN draft reviewed (title <= 80 chars, no marketing fluff)
- [ ] DEV.to draft reviewed (1500-2000 words, code-block density >= 5)
- [ ] Twitter / X thread drafted (each tweet <= 280 chars, full thread <= 12 tweets)
- [ ] Discord welcome message drafted (<= 500 chars, single screen on mobile)
- [ ] Every comms draft passes the HARD-language gate: contains ZERO of `revolutionary`, `10x`, `game-changing`, `disruptive`, `cutting-edge`, `next-gen`, `world-class`, `industry-leading`

## 5. Ops gates (MUST PASS)

- [ ] `git rev-list --count public/main..main` returns `0` (everything pushed to public remote)
- [ ] Git tag for the launch version exists and is signed (e.g. `v0.1.0` or `v1.0.0`)
- [ ] `CHANGELOG.md` has the launch version entry with the launch date
- [ ] `python _tools/cex_doctor.py` re-run AFTER tag creation, still 0 FAIL

## 6. Post-launch monitoring (MUST be wired BEFORE launch)

- [ ] GitHub Issues enabled on the repo (verified by opening a test issue then closing it)
- [ ] GitHub Discussions enabled on the repo
- [ ] Maintainer commits to a 1-week response SLA on issues, documented in `SUPPORT.md`
- [ ] Discord moderation roles assigned to at least 1 human (not the maintainer alone)
- [ ] Backup maintainer named in `SUPPORT.md`, OR `BUS_FACTOR=1` is explicitly disclosed in `SUPPORT.md`
- [ ] Tracking issue OPEN to capture launch-day feedback within 7 days post-launch

## 7. Final signoff (the only gate that opens the door)

- [ ] EVERY box above is checked.
- [ ] `_docs/launch/launch_signoff.md` exists, contains the maintainer's GitHub handle, and contains an ISO-8601 timestamp.
- [ ] The signoff file commit is signed and pushed to `main`.

WILL NOT launch without signoff.

---

## Failure protocol

If any single gate fails at evaluation time:

1. STOP. Do not proceed to the next gate.
2. Open a BLOCKING issue on the repo titled `LAUNCH BLOCKED: <gate-id>`.
3. Assign the issue to the maintainer.
4. Re-run this checklist top-to-bottom AFTER the fix lands on `main`.
5. The previous signoff is INVALIDATED. A fresh signoff MUST be recorded.

## Anti-patterns (will reject signoff)

- Marking a box as checked because the criterion is "almost" met. The criterion IS met or it is NOT met.
- Skipping a gate because "we will get to it post-launch." Post-launch fixes are post-launch issues. Pre-launch gates BLOCK launch.
- Replacing a binary criterion with a subjective one. Every gate is binary. If a gate becomes ambiguous, the signoff IS rejected.
- Treating a green CI run on a side branch as evidence. Only `main` HEAD counts.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p11_qg_n03_primary]] | sibling-gate | 0.40 |
| [[p11_qg_quality_gate]] | parent-pattern | 0.38 |
| [[p11_fb_github_issue_template]] | downstream | 0.30 |
| [[p07_rt_8f_govern]] | upstream | 0.28 |
| [[good_first_issues]] | downstream | 0.50 |
