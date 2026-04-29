---
id: ep04_mechanic_typed_artifacts
kind: course_module
pillar: P05
nucleus: n04
tier: mechanic
language: en
title: "Typed Artifacts at Scale"
version: 1.0.0
quality: null
domain: kinds_taxonomy
difficulty: intermediate
duration_minutes: 10
format: video_10min
cohort_mode: self_paced
content_format: [video, code, text]
episode: 4
series: mechanic
concept: kinds
analogy_set: [type_system, schema_registry, protocol_buffers]
bloom_levels: [Apply, Analyze, Evaluate]
module_number: 4
course: cexai_video_series
kirkpatrick_level: 2
instructor_led: false
wcag_level: AA
scorm_version: "none"
xapi_enabled: false
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
tldr: "301 kinds, each with a typed schema, a 12-ISO builder, and hygiene tooling. This episode shows developers how to read, trace, and enforce the kind system from the CLI."
prerequisites:
  - p05_cm_ep03_mechanic_pillar_domain_model
learning_outcomes:
  - id: lo01
    verb: Trace
    bloom_level: Apply
    statement: "Trace a kind from kinds_meta.json through its builder ISOs to a produced artifact using CLI tools."
  - id: lo02
    verb: Analyze
    bloom_level: Analyze
    statement: "Analyze how three kinds compose (agent + prompt_template + quality_gate) to form a governed agent pipeline."
  - id: lo03
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate whether a given AI output is correctly typed by running cex_hygiene.py --check and interpreting the CRUD rule violations."
assessment_items:
  - id: a01
    type: short_answer
    bloom_level: Apply
    outcome_ref: lo01
    prompt: "Run `python _tools/cex_taxonomy_scout.py --stats`. What is the count of stable kinds? What pillar has the most kinds?"
  - id: a02
    type: code_task
    bloom_level: Analyze
    outcome_ref: lo02
    prompt: "Open archetypes/builders/agent-builder/. List the 12 ISO files and state which 8F function each maps to. Then name the 3 kinds that agent depends_on in kinds_meta.json."
  - id: a03
    type: practical_exercise
    bloom_level: Evaluate
    outcome_ref: lo03
    prompt: "Create a minimal .md file with kind: agent but without a required field. Run cex_hygiene.py scan on it. Which CRUD rule fires? What does the error tell you to fix?"
tags: [course_module, video, roteiro, mechanic, kinds, taxonomy, type_system, schema_registry, protocol_buffers, cexai, cli, builders]
related:
  - "[[ep04_driver_kinds]]"
  - "[[ep03_mechanic_pillar_domain_model]]"
  - "[[ep05_mechanic_multi_agent_sin_lenses]]"
  - "[[p01_kc_8f_pipeline]]"
  - "[[n00_course_module_manifest]]"
  - "[[bld_schema_course_module]]"
---

## Overview

Episode 4 of the CEXAI Mechanic Series. Mechanic tier assumes you have a terminal open
and a cloned repo. Driver tier (ep04_driver_kinds) used car parts, bibles, and game
inventories. Mechanic tier uses the vocabulary you already have: type systems, schema
registries, protocol buffers.

Target learner: developer who understands type safety in code and wants to apply the
same discipline to AI output. The question this episode answers is not "what is a kind"
-- it is "how does the kind system work under the hood and how do I enforce it."

## [0:00-0:30] HOOK

[VISUAL: Terminal. Cursor blinks. No music.]

```
$ python _tools/cex_taxonomy_scout.py --stats
Kinds registered: 301
Status: stable=289  deprecated=8  draft=4
Pillars: P01=31  P02=18  P03=22  P04=26  P05=19  P06=14
         P07=17  P08=16  P09=21  P10=13  P11=24  P12=20
Core kinds: 47
Builder ISOs per kind: 12
Total builder files: 3612
```

[VISUAL: Cursor stops. Number 3612 lingers.]

301 types. Every AI output has a schema.
Not a convention. A registry. Machine-readable. Version-controlled. Enforced at save time.

If you have ever worked with protocol buffers or a schema registry, you know what this
buys you. If you have not -- you are about to.

## [0:30-1:30] PROBLEM

[Tone: precise. Developer mode. No filler.]
[VISUAL: Two columns -- untyped vs typed. Builds line by line.]

Untyped AI output is the equivalent of `Any` in TypeScript. You can pass anything
around. Nothing breaks at write time. Everything breaks at read time.

**Untyped:** no IDE autocomplete on fields, no validation, no guaranteed shape,
no interoperability between tools.

**Typed with kinds:** every artifact has a known schema, a max byte budget,
a builder that knows the required fields, and a hygiene tool that rejects violations
at save time. Same guarantee as a typed language -- enforced earlier, cheaper to fix.

The other failure mode is schema drift. Without a registry, every team member invents
their own field names. `created_at` vs `created` vs `date_created`. Over 100 artifacts,
this becomes unsearchable noise. kinds_meta.json is the schema registry that prevents
drift across 301 types and every team member building on top of them.

[VISUAL: diff between two "knowledge_card" variants with different field names.]
[Speaker note: the diff is the argument. Do not explain it -- let it sit for 2 seconds.]

Zero tolerance for drift is the contract. The registry enforces it.

## [1:30-3:00] CONCEPT

[Tone: architecture deep-dive. Show the structure layers.]
[VISUAL: Three-layer diagram: registry -> builder ISOs -> artifact file]

Three layers that make kinds work.

**Layer 1 -- The Registry: `.cex/kinds_meta.json`**

Each entry is a typed descriptor. Not documentation -- a machine-readable contract.

```json
"agent": {
  "boundary": "Complete agent definition. NOT skill (P04) nor system_prompt (P03).",
  "llm_function": "BECOME",
  "max_bytes": 5120,
  "naming": "p02_agent_{{name}}.md + .yaml",
  "pillar": "P02",
  "status": "stable",
  "depends_on": ["system_prompt", "boot_config", "agent_card"],
  "requires_external_context": false,
  "primary_8f": "F2_become"
}
```

Five fields do most of the work: `boundary` (what this kind is NOT, preventing
collision), `llm_function` (which 8F stage owns production), `max_bytes` (size
contract), `depends_on` (the dependency graph), `primary_8f` (routing signal).

**Layer 2 -- The Builder ISOs: `archetypes/builders/{kind}-builder/`**

Each kind gets 12 instruction files, one per pillar. They are not README files.
They are the production specification. The builder reads them at F2 BECOME before
generating anything.

| ISO File | Pillar | 8F Function | Purpose |
|---|---|---|---|
| bld_knowledge_{kind}.md | P01 | F3 INJECT | Domain context to load |
| bld_model_{kind}.md | P02 | F2 BECOME | Builder persona and identity |
| bld_prompt_{kind}.md | P03 | F6 PRODUCE | Generation instructions |
| bld_tools_{kind}.md | P04 | F5 CALL | Tools available during build |
| bld_output_{kind}.md | P05 | F6 PRODUCE | Output template with vars |
| bld_schema_{kind}.md | P06 | F1 CONSTRAIN | Field definitions and constraints |
| bld_eval_{kind}.md | P07 | F7 GOVERN | Quality gates H01-H10+ |
| bld_architecture_{kind}.md | P08 | F1 CONSTRAIN | Structural patterns |
| bld_config_{kind}.md | P09 | F1 CONSTRAIN | Runtime configuration |
| bld_memory_{kind}.md | P10 | F3 INJECT | Learned patterns from past builds |
| bld_feedback_{kind}.md | P11 | F7 GOVERN | Soft scoring dimensions |
| bld_orchestration_{kind}.md | P12 | F8 COLLABORATE | Compile and signal protocol |

**Layer 3 -- The Artifact**

The produced `.md` file with YAML frontmatter. Schema-validated by cex_doctor.py.
Size-enforced by the hygiene tool. Indexed by cex_index.py. Peer-scored by cex_score.py.

The contract runs end to end. Type system, not convention.

## [3:00-5:00] DEMO

[Tone: terminal-first. Real output. No decoration.]
[VISUAL: Split terminal -- left: taxonomy_scout, right: hygiene output]

**Demo 1: taxonomy_scout --stats**

```bash
$ python _tools/cex_taxonomy_scout.py --stats
```

Expected output shows kind counts by pillar, core vs non-core split, stable vs draft
vs deprecated status. This is the health dashboard for the type registry. Run it weekly.
The `--report` flag shows recently added kinds and deprecation candidates.

**Demo 2: hygiene scan on a well-formed artifact**

```bash
$ python _tools/cex_hygiene.py scan
```

Clean repo output: zero violations. The hygiene tool enforces 8 CRUD rules:
no orphan compiled artifacts, no stale temp files, no out-of-scope kinds in wrong
pillar directories, no report accumulation, no dispatch leftovers. These are not
style preferences -- they are correctness rules. An artifact in the wrong pillar
directory breaks the retrieval index.

**Demo 3: trace a kind's builder ISOs**

```bash
$ ls archetypes/builders/agent-builder/
bld_knowledge_agent.md    bld_schema_agent.md
bld_model_agent.md        bld_eval_agent.md
bld_prompt_agent.md       bld_architecture_agent.md
bld_tools_agent.md        bld_config_agent.md
bld_output_agent.md       bld_memory_agent.md
bld_feedback_agent.md     bld_orchestration_agent.md
```

12 files. 12 pillars. 1 kind. Open bld_schema_agent.md to see the field contract.
Open bld_eval_agent.md to see the quality gates. This is the complete specification
for every agent artifact in the system. Not a wiki page -- a machine-readable build spec.

[Speaker note: open one ISO in the terminal and scroll it. Let them see the density.
Do not summarize it. Show the actual content for 5 seconds then move on.]

## [5:00-7:00] DEEP DIVE

[Tone: architectural. Composition is the payoff.]
[VISUAL: Dependency graph: three kinds connected by arrows]

Kinds compose. This is where the type system earns its keep.

**Governed agent pipeline -- three kinds, one contract:**

```
knowledge_card  -->  system_prompt  -->  quality_gate
     |                    |                   |
 P01 (Know)           P03 (Prompt)       P11 (Feedback)
 F3 INJECT            F2 BECOME          F7 GOVERN
 max: 4096B           max: 4096B         max: 4096B
```

Step 1: A `knowledge_card` is produced about the agent's domain. It holds
structured facts -- competitive landscape, vocabulary, constraints. This feeds
the agent's context at F3 INJECT.

Step 2: A `system_prompt` is produced that references the knowledge_card. It
defines the agent's identity, tone, and constraints. This is loaded at F2 BECOME.
The kind system ensures the system_prompt knows it depends on a knowledge_card --
see `depends_on` in kinds_meta.json.

Step 3: A `quality_gate` is produced that defines the evaluation criteria for
every output the agent produces. Hard gates block malformed output. Soft gates
score quality. The gate references the agent's kind schema -- it knows what fields
are required and what size budget applies.

The result: a typed, governed, composable agent pipeline where every component
has a schema, a builder, and a quality contract. No component is an anonymous blob.
Any tool that reads kinds_meta.json can traverse the dependency graph without
reading the content of the files.

This is the X in CEXAI. Exchange between components is possible because the
components are typed. The graph has edges because the nodes have contracts.

**Dependency traversal in code:**

```python
import json
from pathlib import Path

kinds_meta = json.loads(Path(".cex/kinds_meta.json").read_text())

def dependencies(kind_name):
    return kinds_meta.get(kind_name, {}).get("depends_on", [])

# agent -> ['system_prompt', 'boot_config', 'agent_card']
print(dependencies("agent"))

# Walk the graph
def full_dependency_tree(kind, seen=None):
    if seen is None:
        seen = set()
    if kind in seen:
        return {}
    seen.add(kind)
    deps = dependencies(kind)
    return {kind: {d: full_dependency_tree(d, seen) for d in deps}}
```

Zero hardcoding. The schema drives the graph. Add a new kind to kinds_meta.json
and every tool that reads the registry immediately knows about it.

## [7:00-8:30] EXERCISE

[Tone: direct. This is the verification step, not optional.]
[VISUAL: Terminal. Three tasks numbered. Each has a concrete expected output.]

**Exercise: Pick a kind, trace it end to end.**

Choose any kind from the registry. Recommendations if you are stuck:
`knowledge_card` (P01, core), `prompt_template` (P03, core), `quality_gate` (P11).

**Task 1 -- Read the registry entry:**
```bash
python -c "
import json
data = json.load(open('.cex/kinds_meta.json'))
import sys; kind = sys.argv[1]
print(json.dumps(data[kind], indent=2))
" knowledge_card
```

Note the `depends_on`, `max_bytes`, `llm_function`, and `boundary` fields.
Write them down. These are the structural constraints of your chosen kind.

**Task 2 -- Trace the builder ISOs:**
```bash
ls archetypes/builders/knowledge-card-builder/
```

Open bld_schema_knowledge_card.md. Find the required frontmatter fields.
Open bld_eval_knowledge_card.md. Find the HARD gates (H01 through H0N).
These are the gates your artifact must pass before it is accepted.

**Task 3 -- Run hygiene on a draft:**

Create a minimal file:
```bash
cat > /tmp/test_artifact.md << 'EOF'
---
id: test_kc_draft
kind: knowledge_card
pillar: P01
quality: null
---
## Content
Draft content here.
EOF
python _tools/cex_hygiene.py scan
```

The scan will not find your temp file (it lives outside the repo). That is correct
behavior -- hygiene enforces that artifacts live in their canonical pillar directories.
Move the file to `N04_knowledge/P01_knowledge/` and scan again. Now the type system
can locate it, validate it, and index it.

**Expected outcome:** You can state, from memory, the required fields, max size,
pillar, and at least 3 HARD gates for your chosen kind. If you cannot, re-read
the bld_schema and bld_eval ISOs for that kind.

## [8:30-9:30] RECAP

[Tone: dense. Developer bullets. No softening.]
[VISUAL: Three bullets, code-formatted labels.]

**1. The registry is the contract.**
`.cex/kinds_meta.json` is the schema registry for 301 types. Each entry carries
`boundary`, `depends_on`, `max_bytes`, `llm_function`, and `primary_8f`. Any tool
in the system reads this file to understand the type graph. No hardcoding.

**2. The 12 builder ISOs are the build specification.**
`archetypes/builders/{kind}-builder/` contains 12 files, one per pillar, covering
the complete build contract: schema (F1), identity (F2), context (F3), tools (F5),
template (F6), quality gates (F7), compile protocol (F8). Reading the ISOs is
reading the spec, not the documentation.

**3. Kinds compose via `depends_on`.**
An `agent` depends on `system_prompt`, `boot_config`, and `agent_card`. These are
typed edges in a traversable graph. Composition is not convention -- it is declared
in the registry and enforced by the hygiene tool. Build with the graph or build
outside it. There is no third option.

## [9:30-10:00] CTA

[Tone: direct. No hype.]
[VISUAL: github.com/GatoaoCubo/cex]

Clone the repo. Run `python _tools/cex_taxonomy_scout.py --stats`.
Pick one kind that matches something you are building right now.
Read its builder ISOs. You now have a complete build specification for that type of AI output.

Episode 5: 7 nuclei, each with a sin lens, each owning a domain. Mechanic angle covers
the dispatch protocol, the agent spawn architecture, and crew composition from the CLI.

github.com/GatoaoCubo/cex -- in the description. See you in Ep 5.

## Accessibility Notes

- 4.5:1 contrast ratio on all terminal output overlays (WCAG 2.2 AA, SC 1.4.3)
- Closed captions required for all video segments (WCAG 1.2.2)
- Code blocks have syntax highlighting with screen-reader-compatible alt labels
- No color-only signals (WCAG 1.4.1) -- terminal output uses text labels not color codes
- Speaker notes are production-only, not displayed to learners

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|---|---|---|
| L1 Reaction | 3-question in-player survey (pacing, clarity, CLI reproducibility) | End of video |
| L2 Learning | Assessment items a01-a03 (terminal output reading + code task) | Immediately after |
| L3 Behavior | "Traced a kind end-to-end in own repo?" check-in | 14 days post-watch |
| L4 Results | Cohort hygiene score average (cex_hygiene.py clean rate) | 90-day close |

## Related Artifacts

| Artifact | Relationship | Score |
|---|---|---|
| [[ep04_driver_kinds]] | sibling_driver | 0.88 |
| [[ep03_mechanic_pillar_domain_model]] | upstream | 0.72 |
| [[ep05_mechanic_multi_agent_sin_lenses]] | downstream | 0.68 |
| [[p01_kc_8f_pipeline]] | related | 0.44 |
| [[n00_course_module_manifest]] | related | 0.31 |
| [[bld_schema_course_module]] | upstream | 0.29 |
