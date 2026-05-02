# Example 08 -- Add Your Own Vertical Nucleus

End-to-end OSS walkthrough for `cex_new_nucleus.py`. Any contributor can fork
this repo, decide a domain (legal, healthcare, fintech, edtech, govtech...),
and bootstrap a fully wired nucleus skeleton in one command.

The 9-asset bootstrap (rule file, nucleus_def, agent_card, vocabulary KC,
component_map, sub-agent, 4 boot scripts, scoped permissions) plus the
12-pillar fractal are generated from a single call. You then customize the
domain content and open a PR.

---

## Why a vertical nucleus?

CEXAI ships with 7 operational nuclei (N01 intelligence ... N07 orchestrator).
N08+ are **community verticals** -- domain-specific extensions that inherit
the universal 8F protocol but add their own:

- Sin lens (the optimization bias under ambiguity)
- Controlled vocabulary (industry-standard terminology)
- Domain knowledge cards
- Domain-specific kinds (workflows, schemas, evals)

Examples of natural verticals:

| Vertical | Sin | Why |
|----------|-----|-----|
| Healthcare (FHIR, HL7) | Knowledge Gluttony | clinical data completeness wins |
| Fintech (PCI, payments) | Strategic Greed | revenue + risk optimization |
| Edtech (LMS, SCORM) | Inventive Pride | pedagogical precision |
| Legal (contracts) | Gating Wrath | regulatory enforcement |
| Govtech (public services) | Comparative Envy | benchmark against peers |

---

## 1. Prerequisites

Before scaffolding, make sure you have:

| Requirement | Why | How to install |
|-------------|-----|----------------|
| Python 3.10+ | runs `cex_new_nucleus.py` and `cex_doctor.py` | https://python.org |
| A fork of cex | so you can PR your nucleus back upstream | `gh repo fork GatoaoCubo/cex` |
| Domain knowledge | populate vocabulary + component map | bring your industry expertise |

The scaffolder has zero non-stdlib dependencies. It runs cross-platform
(Windows / macOS / Linux) via `pathlib`.

---

## 2. Decide your domain + sin

A vertical nucleus needs a domain (the WHAT) and a sin (the HOW). Pick using
the table in `_tools/cex_new_nucleus.md`. For this walkthrough we'll create a
fictional **N08 legal** with sin `wrath` -- legal optimizes for regulatory
enforcement, which maps to Gating Wrath.

Decision rules:

1. The domain must NOT already be covered by N01-N06 (check
   `N0{1-6}_*/P08_architecture/nucleus_def_*.md`).
2. The domain must have a clear vocabulary boundary (no overlap with existing
   canonical terms).
3. The sin must match the domain's optimization target.

---

## 3. Scaffold the nucleus

```bash
# Preview first (always!)
python _tools/cex_new_nucleus.py 08 legal wrath --dry-run

# When happy with the plan, apply
python _tools/cex_new_nucleus.py 08 legal wrath
```

Expected output (apply mode):

```
=== cex_new_nucleus: Applied ===
Nucleus: N08 (n08)
Domain:  legal
Sin:     Gating Wrath (wrath) -- quality gating, enforcement, regulation

Plan: 27 actions ({'mkdir': 15, 'write': 11, 'append': 1})

Files to create:
  [write] N08_legal/rules/n08-legal.md
  [write] N08_legal/P02_model/nucleus_def_n08.md
  [write] N08_legal/P08_architecture/agent_card_n08.md
  [write] N08_legal/P01_knowledge/kc_legal_vocabulary.md
  [write] N08_legal/P08_architecture/component_map_n08.md
  [write] .claude/agents/n08-legal.md
  [write] boot/n08.ps1
  [write] boot/n08_codex.ps1
  [write] boot/n08_gemini.ps1
  [write] boot/n08_ollama.ps1
  [write] .claude/nucleus-settings/n08.json
  [append] .cex/config/nucleus_models.yaml

Created: 15 dirs, 11 files, 1 appended

cex_doctor.py: [OK] Summary: ...

Next steps:
  1. Edit N08_legal/rules/n08-legal.md (customize identity)
  2. Replace TODOs in N08_legal/P01_knowledge/kc_legal_vocabulary.md
  3. python _tools/cex_doctor.py
  4. git add ...
  5. git commit -m "[n08] scaffold legal nucleus (Gating Wrath)"
```

---

## 4. Customize the rule file

Open `N08_legal/rules/n08-legal.md`. The scaffolder generated a generic
template -- replace the routing tables and properties with legal-specific
language:

```markdown
# N08 Legal Rules

## Identity
- Domain: contracts, compliance, regulatory analysis
- Sin: Gating Wrath -- regulatory enforcement is non-negotiable

## When You Are N08
1. Your artifacts live in N08_legal/
2. You specialize in legal document analysis with citation precision
3. Every claim MUST cite a statute / case / regulation
4. Compliance gaps block publication -- no exceptions
```

The rule file is loaded at every N08 boot, so spend time here.

---

## 5. Add the first knowledge_card to populate the vocabulary

The scaffolder created a vocabulary stub with TODO placeholders. Replace the
placeholders with real legal terms:

`N08_legal/P01_knowledge/kc_legal_vocabulary.md`:

```markdown
| Term | Industry Definition | N08 Domain Application | Anti-Pattern |
|------|--------------------|-----------------------|-------------|
| precedent | a prior court ruling that binds future similar cases | every legal opinion cites >= 3 binding precedents | "an old case" |
| statute_of_limitations | time-limit for filing a legal claim | mandatory metadata on every contract artifact | "the deadline" |
| fiduciary_duty | legally enforceable obligation to act in another's interest | governance check on agent_card outputs | "doing the right thing" |
| material_breach | violation that destroys the contract's purpose | quality_gate H05 in legal contracts | "a big mistake" |
| due_diligence | systematic investigation before a transaction | F3 INJECT step requirement for legal builds | "checking things" |
```

A vocabulary KC with 5-10 real terms unlocks the F2b SPEAK protocol -- N08
will use legal tradecraft terminology automatically.

---

## 6. Validate the wiring

Run cex_doctor.py and the N07 self-audit:

```bash
python _tools/cex_doctor.py
python _tools/cex_n07_self_audit.py
```

Both should report `0 FAIL`. If you see warnings about missing dirs, run
`python _tools/cex_n07_self_audit.py --fix`.

---

## 7. Test-dispatch the nucleus

On Windows:

```powershell
# From a Claude Code session (N07 orchestrator):
bash _spawn/dispatch.sh solo n08 "Smoke test: produce a one-line knowledge_card about contract law"
```

On macOS / Linux:

```bash
bash _spawn/dispatch.sh solo n08 "Smoke test: produce a one-line knowledge_card about contract law"
```

The boot script reads `.cex/runtime/handoffs/n08_task.md`, loads the rule file
+ vocabulary KC, runs the 8F pipeline, and writes its output to `N08_legal/`.

---

## 8. Open a pull request

Once the nucleus is generating quality artifacts:

```bash
git checkout -b feat/n08-legal-vertical
git add N08_legal/ boot/n08*.ps1 .claude/agents/n08-legal.md \
       .claude/nucleus-settings/n08.json .cex/config/nucleus_models.yaml
git commit -m "[N08] scaffold legal vertical nucleus (Gating Wrath)"
git push origin feat/n08-legal-vertical
gh pr create --title "Add N08 legal vertical nucleus" --body "..."
```

If your fork lives downstream of cex itself, open the PR against
`GatoaoCubo/cex:main`. Otherwise, keep it inside your own fork.

---

## Worked example: N08 legal (Gating Wrath)

| Step | Command | Result |
|------|---------|--------|
| 1 | `python _tools/cex_new_nucleus.py 08 legal wrath --dry-run` | Plan preview, 27 actions, exit 0 |
| 2 | `python _tools/cex_new_nucleus.py 08 legal wrath` | 15 dirs + 11 files + 1 yaml append |
| 3 | Edit `N08_legal/rules/n08-legal.md` | Replace generic routing with legal-specific |
| 4 | Edit `N08_legal/P01_knowledge/kc_legal_vocabulary.md` | Add 5-10 real legal terms |
| 5 | `python _tools/cex_doctor.py` | 0 FAIL |
| 6 | `python _tools/cex_n07_self_audit.py` | 0 FAIL |
| 7 | `bash _spawn/dispatch.sh solo n08 "test"` | Nucleus boots, produces artifact |
| 8 | `git add ... && git commit && gh pr create` | Vertical lives in your repo |

Total time: ~30 minutes (most of it customizing vocabulary + rule file).

---

## Troubleshooting

| Symptom | Cause | Fix |
|---------|-------|-----|
| `ERROR: nucleus_num must be >= 08` | Tried `07` or lower | N00-N07 are reserved system nuclei |
| `ERROR: target dir already exists` | A nucleus with that number already exists | Pick a higher number (or remove the dir if you're rerunning) |
| `ERROR: sin must be one of [...]` | Misspelled or non-canonical sin | Use one of: envy/lust/pride/gluttony/wrath/greed/sloth |
| Doctor reports FAIL after scaffolding | Frontmatter parse error in a generated file | Open the failing file, check YAML syntax (most likely a colon in a value) |
| Boot script does not find handoff | `.cex/runtime/handoffs/n0X_task.md` missing | Write a handoff first, OR boot with no handoff to test "ready" mode |

---

## See also

- `_tools/cex_new_nucleus.md` -- full CLI reference + sin lens table
- `.claude/rules/new-nucleus-bootstrap.md` -- canonical 9-asset bootstrap spec
- `examples/05_grid_mission/` -- once N08 exists, dispatch it as part of a grid
- `examples/03_multi_nucleus_crew/` -- compose N08 with existing nuclei via crew_template
- `_docs/UPGRADING.md` -- pull-model conflict handling for `nucleus_models.yaml`
