---
id: kc_universal_llm_techniques
kind: knowledge_card
pillar: P01
nucleus: n04
title: "Universal LLM Mastery Techniques -- Companion Card for the Driver Podcast"
version: 1.0.0
created: "2026-05-02"
updated: "2026-05-02"
author: knowledge-card-builder
domain: methodology
course: cexai_video_series
quality: null
tags: [knowledge_card, video_series, companion, cexai, universal_llm, prompt_engineering, podcast_v2]
tldr: "Seven universal LLM mastery techniques surfaced by the v2 podcast cut: open variables, meta-construction, reusable templates, prompt engineering lenses, zero-token automation, persistence architecture, composability contracts, runtime-agnostic design, and bootstrap from convention. Each maps to a CEXAI artifact and applies far beyond CEXAI."
when_to_use: "Read after any episode 02-10 to translate the CEXAI-specific demonstration into a portable LLM design technique you can apply on any stack."
keywords: [open variables, meta-construction, reusable templates, sin lens, zero-token, persistence architecture, composability contract, runtime-agnostic, convention over configuration]
long_tails:
  - what universal llm techniques does cexai demonstrate
  - how to design open variables in llm prompts
  - persistence architecture pattern for llm output
  - zero-token automation patterns for llm cost reduction
axioms:
  - "ALWAYS leave operational variables open at the contract layer; resolve them at call time."
  - "NEVER let an LLM do work that a deterministic tool can do; the cost gap is order of magnitude."
  - "IF a knowledge artifact lacks schema + version + quality, THEN it is not tradeable -- it is forest noise."
linked_artifacts:
  primary: int_ep01_what_is_cexai
  related:
    - int_ep02_8f_pipeline
    - int_ep03_twelve_pillars
    - int_ep04_kinds
    - int_ep05_nuclei
    - int_ep06_cli_tools
    - int_ep07_git_intelligence
    - int_ep08_exchange
    - int_ep09_multi_runtime
    - int_ep10_build_jarvis
density_score: 0.92
data_source: "Distilled from spec_podcast_oss_v2_decompose_dispatch §8 + canonical CEXAI rules + v1 interview corpus"
related:
  - p01_kc_8f_pipeline
  - p01_kc_cex_project_overview
  - p01_kc_orchestration_best_practices
  - kc_ep01_what_is_cexai
  - kc_ep06_cli_tools
  - kc_ep07_git_intelligence
  - kc_ep08_exchange
  - kc_ep09_multi_runtime
---

# Universal LLM Mastery Techniques -- Companion Card

## Why this card exists

The v1 Driver podcast taught CEXAI. The v2 cut surfaces what CEXAI is an
*instance* of: nine general-purpose techniques every team will rediscover the
hard way unless they are named, written down, and grounded in a working
example. This card is the named index. Each technique points to a real
CEXAI file you can open, read, and copy.

If you take nothing else from the series, take these seven primitives. They
outlive any specific framework -- including this one.

## Quick Reference

| # | Technique | Host Episode | Concrete CEXAI Example |
|---|-----------|-------------|--------------------------|
| 1 | Open Variables | Ep02 | `.cex/config/podcast_config.yaml` -- `voices.host` resolved at call time |
| 2 | Meta-Construction | Ep03 | `.claude/rules/8f-reasoning.md` + N00 Genesis -- the system that builds itself |
| 3 | Reusable Templates | Ep04 | `archetypes/builders/agent-builder/bld_*_agent.md` -- 12 ISOs become any agent |
| 4 | Prompt Engineering Lenses | Ep05 | `.cex/config/nucleus_sins.yaml` -- 7 lenses, one per nucleus |
| 5 | Zero-Token Automation | Ep06 | `_tools/cex_doctor.py` + `cex_compile.py` -- 150+ deterministic tools |
| 6 | Persistence Architecture | Ep07 | git + frontmatter contract + `cex_retriever.py` -- typed memory |
| 7 | Composability Contracts | Ep08 | every artifact's frontmatter (kind + version + quality) |
| 8 | Runtime-Agnostic Prompt Design | Ep09 | `tpl_prompt_package.md` -- portable Markdown bridge |
| 9 | Bootstrap From Convention | Ep10 | `.cex/kinds_meta.json` -- typed frontmatter as MVC for LLM infra |

> Topics 1-7 are the seven canonical techniques. 8 and 9 are extensions surfaced
> by the deepest episodes; counted separately so each episode owns one anchor.

---

## 1. Open Variables (Ep02)

### Definition
A configuration field that is left intentionally blank in the contract and
resolved at call time -- by CLI flag, env var, or a downstream LLM that picks
contextually. The opposite of hardcoding.

### Where it appears in CEXAI
`.cex/config/podcast_config.yaml` declares `voices.host: en-US-AriaNeural` as a
*fallback*, not a default. The skill `.claude/skills/podcast.md` documents the
resolution order: CLI flag > env var > config file > fallback. Any caller can
pass `--voice-host pt-BR-FranciscaNeural` without editing a single line of code.

### How to apply it outside CEXAI
1. List every operational parameter your prompt or pipeline references.
2. For each, ask: *who decides this value, and when?* If the answer is "a human
   editing source," it is a hardcoded leak. Move it to a config layer.
3. Document the resolution order so the next caller knows the override path.
4. Never let an LLM rediscover a parameter every call -- it is an open variable
   exactly so the caller can inject the right value once.

### Pitfalls
- Leaving variables open without documenting the override path is just hidden
  global state. Resolution order is non-negotiable.
- "Open" does not mean "always required." Provide a sensible fallback for
  unattended runs; require nothing for happy-path callers.

---

## 2. Meta-Construction (Ep03)

### Definition
A filing system whose structure mirrors itself at every scale. The same shape
governs the system, every subsystem, every component, every artifact -- so once
the shape is learned, navigation is automatic. Convention over configuration,
made fractal.

### Where it appears in CEXAI
The 12-pillar shape repeats four times: at N00 Genesis (system), at every
nucleus N01-N07 (each has its own P01-P12), at every builder (12 ISOs per
kind), and at every artifact (one pillar per file). `.claude/rules/8f-reasoning.md`
encodes how the structure builds itself; new nuclei copy the shape from
`.claude/rules/new-nucleus-bootstrap.md` and inherit the entire fractal for free.

### How to apply it outside CEXAI
1. Pick the smallest stable structural unit (in CEXAI: 12 pillars).
2. Reuse that exact unit at every scale up and down -- system, subsystem,
   component, artifact. Resist the urge to "simplify" at the leaves.
3. Make the structure declarative: a directory tree, a frontmatter schema, a
   YAML manifest. Anything that can be read by a script.
4. Now your filing system can describe itself, validate itself, and grow itself.

### Pitfalls
- Fractal does not mean fancy. Keep the unit small and obvious.
- If you cannot name every wall of your structure with a one-line purpose, the
  fractal is not yet stable -- iterate before extruding it.

---

## 3. Reusable Templates (Ep04)

### Definition
One typed contract becomes a factory for infinite variants. The kind contract
declares required fields, byte caps, validation gates, and 12 instruction
files. Every instance of the kind inherits all of it -- no negotiation, no
reinvention. Template-first construction.

### Where it appears in CEXAI
`archetypes/builders/agent-builder/` contains 12 instruction files
(`bld_model_agent.md`, `bld_prompt_agent.md`, `bld_eval_agent.md`, etc). Every
agent in CEXAI -- 282 today -- is built from those same 12 ISOs. The agent
that researches competitors, the agent that writes ad copy, the agent that
audits code: same template, different content.

### How to apply it outside CEXAI
1. For each major output your team produces with LLMs, write the *contract*
   first: schema, required sections, validation rules, byte cap.
2. Write *instructions* for that contract once. Twelve files, four files,
   one file -- whatever your domain needs. They become the template.
3. Now generation is "load template, fill slots." Variation lives at the
   slots, not at the structure. Quality is automatic because the template
   already encodes what good looks like.

### Pitfalls
- Templates rot. Version them. When the schema changes, every instance can be
  re-validated against the new contract -- so the migration cost is bounded.
- Resist creating a kind for every variation. The point is reuse; ten kinds
  used heavily beats three hundred kinds used once.

---

## 4. Prompt Engineering Lenses (Ep05)

### Definition
Assigning each agent (or each prompt variant) a single optimization function --
a "lens" -- so it is incapable of being average. Different lenses make
different decisions when facing the same ambiguous input. Lenses are
optimization biases, not personality flavoring.

### Where it appears in CEXAI
`.cex/config/nucleus_sins.yaml` (referenced via N00 Genesis) maps each nucleus
to one of the seven deadly sins as its lens. N01 Intelligence runs with
Analytical Envy. N05 Operations runs with Gating Wrath. The lens decides which
direction the nucleus leans when the data is ambiguous, the timeline is tight,
or two valid options compete.

### How to apply it outside CEXAI
1. List the work your team produces with LLMs. Group by *cognitive disposition*
   needed: research, copy, governance, sales, code review, etc.
2. Give each disposition a single lens. The lens is one sentence: "always
   prefer more sources" or "block on any structural defect" or "maximize
   conversion."
3. Build a separate prompt variant per lens. No general-purpose prompt. The
   variants live in source control and route by domain.

### Pitfalls
- A lens is a *bias*, not a personality. "Be punchy" is not a lens. "Gate any
  output below quality 8.0" is.
- Solo prompt engineers can use this too: maintain three or four prompt
  variants of the same task, each with a distinct lens, and route by signal.

---

## 5. Zero-Token Automation Patterns (Ep06)

### Definition
A discipline of identifying which operations should *never* touch an LLM.
Validation, search, compilation, routing, and any deterministic check are
strictly cheaper, faster, and more reliable as code than as inference.

### Where it appears in CEXAI
`_tools/cex_doctor.py` validates frontmatter, body size, density, and wikilinks
in 0.3 seconds per artifact, zero tokens. `_tools/cex_retriever.py` runs TF-IDF
similarity across the whole corpus. `_tools/cex_compile.py` shaves Markdown
into machine-readable YAML. Six of the eight 8F functions run at zero tokens;
only F4 REASON and F6 PRODUCE require a model.

### How to apply it outside CEXAI
1. Audit your current LLM-touching pipeline. For each call, ask: *is the
   answer deterministic?* If yes, replace with code.
2. Common candidates: input schema validation, output formatting, file routing,
   exact-string search, JSON/YAML transformation, hash-based deduplication.
3. The cost saving is roughly the percentage of clerical operations in your
   stack. Most pipelines burn 30-50% of tokens on work a Python script can do.

### Pitfalls
- Resist the urge to write code for things that *look* deterministic but
  involve semantic judgment ("is this argument persuasive?"). That is still
  inference work. Keep the line clean.
- Tools must be peer-reviewed too. A buggy validator silently blocks good
  artifacts forever.

---

## 6. Persistence Architecture for Any LLM (Ep07)

### Definition
A durable substrate for LLM output that combines three primitives: an
immutable commit history, a labeled frontmatter contract on every artifact,
and a retrieval mechanism that lets the system query its own past. Together
they turn disposable conversations into accruing intelligence -- on any
provider.

### Where it appears in CEXAI
Every artifact ships with frontmatter declaring kind, pillar, version, and
quality. Every save is a git commit (an immutable snapshot, dated, reasoned).
`_tools/cex_retriever.py` uses the corpus as memory, returning ranked
references in milliseconds. The combination is what episode 7 calls
"intelligence as a balance sheet entry."

### How to apply it outside CEXAI
1. Commit your LLM outputs. Not into a chat history. Into a real version-
   controlled repository, with a real commit message explaining intent.
2. Put a frontmatter contract on every artifact. At minimum: id, kind, version,
   author, date. Everything else is upgrade.
3. Build (or borrow) a retriever that can search by kind, date, and content.
   Even a 100-line TF-IDF script qualifies. The threshold is "queryable" not
   "fancy."
4. Now your stack has memory. Tomorrow's prompt can read yesterday's output
   without you copy-pasting it.

### Pitfalls
- A folder of files is not persistence -- it is a graveyard. The frontmatter
  contract is what makes the folder queryable.
- A retriever without quality scoring returns noise. Score what you store.

---

## 7. Composability Contracts (Ep08)

### Definition
The set of universal trust primitives that make a knowledge artifact
tradeable: schema (declares what it is), version history (shows how it
evolved), and quality score (independent verdict on whether it is good). Any
two artifacts with these three primitives can be composed, forked, audited,
or sold without further negotiation.

### Where it appears in CEXAI
Every CEXAI artifact has all three. Schema lives in frontmatter (`kind:`,
`pillar:`, required fields). Version lives in git plus a `version:` field.
Quality lives in the `quality:` field, set to null on creation and filled by a
peer reviewer (never self-scored). The Exchange (the X) is built on these
three primitives -- without them, every artifact is forest noise.

### How to apply it outside CEXAI
1. For every artifact your team produces with LLMs, attach a schema label, a
   version string, and a quality verdict from a different reviewer than the
   author.
2. Store all three with the artifact, not in a separate database. Frontmatter
   is the simplest viable mechanism; a JSON sidecar works too.
3. Now your team can fork, compose, and license each other's work. Without
   these three, every collaboration is renegotiation.

### Pitfalls
- Self-scoring is sycophancy with extra steps. Always assign quality to a
  different agent than the one who produced the work.
- Schemas drift faster than people think. Version every schema and validate
  artifacts against the schema version they were built under.

---

## 8. Runtime-Agnostic Prompt Design (Ep09)

### Definition
Designing prompts and templates from day one to be portable across model
providers. No hardcoded model name, no provider-specific syntax, no reliance
on features that exist only on one stack. Every prompt is a Markdown file that
any model can read.

### Where it appears in CEXAI
`N00_genesis/P03_prompt/tpl_prompt_package.md` is the bridge artifact between
Mode B Stage 1 (any planner model) and Stage 2 (any generator model). It is
plain Markdown with a documented schema. The same prompt_package runs through
Claude, Gemini, or Ollama with identical structure. The model line in
`.cex/config/nucleus_models.yaml` is one open variable away from the artifact.

### How to apply it outside CEXAI
1. Strip provider-specific syntax from your prompts. No system messages tied
   to a single API shape; keep the prompt as portable text.
2. Encode the prompt as a file, not a string buried in code. A file can be
   diffed, version-controlled, and read by any runtime.
3. When a model is deprecated or repriced, you change one config line. Not
   one prompt rewrites itself.

### Pitfalls
- "Runtime-agnostic" does not mean "lowest common denominator." Use rich
  prompts. Just keep them in portable form.
- Some features (tool calling, JSON mode) are not portable yet. When you must
  use them, isolate them behind a thin adapter so swap cost stays small.

---

## 9. Bootstrap From Convention (Ep10)

### Definition
Building an entire LLM infrastructure on top of typed frontmatter as the
single addressing primitive -- the way MVC bootstrapped web apps on top of
"the URL is the route." Once a single convention names every artifact's kind,
pillar, version, and quality, every higher-level capability (validation,
retrieval, composition, governance, exchange) follows mechanically.

### Where it appears in CEXAI
`.cex/kinds_meta.json` is the root convention: 301 kind names, each declaring
its pillar, builder path, and required fields. Every tool in `_tools/` reads
this file. Every nucleus reads it. Every builder ISO references it. The
*entire* CEXAI infrastructure is composed on top of one typed registry.
Replace it with a folder of free-text files and the system does not exist.

### How to apply it outside CEXAI
1. Pick one convention small enough to fit on one page. Frontmatter shape, file
   naming, directory layout -- pick the smallest unit that, if everyone
   followed it, would unblock the next ten capabilities you want.
2. Write a one-page spec for the convention. Make it boring. Make it
   immutable for the next 12 months.
3. Build the next ten capabilities on top, each as code that reads the
   convention. Validation is "read the convention, check compliance."
   Retrieval is "read the convention, index the keys." Exchange is "read the
   convention, expose the artifact." Compounding starts.

### Pitfalls
- Convention is power, but only if it is enforced. A pre-commit hook that
  rejects convention violations is non-negotiable.
- The biggest mistake is making the convention too rich. Boring conventions
  win. Add fields only when ten artifacts beg for them.

---

## How to use this card while watching the podcast

Each affected episode (Ep02-Ep10) anchors one of these techniques. The
metaphor in each episode -- jazz quartet, cathedral, kitchen, trauma team,
carpenter, Library of Alexandria, mycelium, electrical grid, Gutenberg press
-- is local. The technique behind the metaphor is universal.

When you finish an episode, come back here, find the technique, read the
"How to apply outside CEXAI" steps, and try the move on your own stack the
same week. Practice is what installs the technique. The episode tells you the
move exists.

## Further Reading

| Artifact | Why |
|----------|-----|
| [[kc_ep01_what_is_cexai]] | Anchor episode -- introduces every primitive listed here |
| [[kc_ep02_8f_pipeline]] | Mode A vs Mode B -- ground for techniques 1, 8 |
| [[kc_ep06_cli_tools]] | Zero-token automation operationalized |
| [[kc_ep07_git_intelligence]] | Persistence architecture in production |
| [[kc_ep08_exchange]] | Composability contracts as a market protocol |
| [[p01_kc_8f_pipeline]] | Canonical 8F reference |
| [[p01_kc_orchestration_best_practices]] | Where these techniques meet orchestration |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[int_ep02_8f_pipeline]] | hosts technique 1 | 0.55 |
| [[int_ep03_twelve_pillars]] | hosts technique 2 | 0.55 |
| [[int_ep04_kinds]] | hosts technique 3 | 0.55 |
| [[int_ep05_nuclei]] | hosts technique 4 | 0.55 |
| [[int_ep06_cli_tools]] | hosts technique 5 | 0.55 |
| [[int_ep07_git_intelligence]] | hosts technique 6 | 0.55 |
| [[int_ep08_exchange]] | hosts technique 7 | 0.55 |
| [[int_ep09_multi_runtime]] | hosts technique 8 | 0.55 |
| [[int_ep10_build_jarvis]] | hosts technique 9 | 0.55 |
| [[p01_kc_cex_project_overview]] | upstream | 0.30 |
