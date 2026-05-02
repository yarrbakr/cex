---
id: p07_cc_video_series
kind: curriculum_config
pillar: P07
version: "2.0.0"
created: "2026-04-29"
updated: "2026-05-02"
author: curriculum-config-builder
strategy: self_paced
difficulty_metric: bloom_taxonomy_level
num_phases: 3
warmup_fraction: 0.1
data_sources:
  - cm_driver_01_structured_thinking
  - cm_driver_02_seven_sins
  - cm_driver_03_twelve_pillars
  - cm_driver_04_naming_things
  - episodes_01_to_10_video_10min
  - kc_universal_llm_techniques
domain: cexai_video_education
quality: null
tags: [curriculum, video_series, self_paced, bloom, three_tiers, cexai, universal_llm_v2]
nucleus: n04
title: "CEXAI Video Series -- 10 Concepts x 3 Tiers Curriculum Map"
tldr: "Self-paced 10-episode video curriculum across Driver/Mechanic/Architect tiers; Bloom Remember->Create; 3 learning paths; Architect certification. v2.0 (2026-05-02): adds universal application objective per episode."
related:
  - cm_driver_01_structured_thinking
  - cm_driver_02_seven_sins
  - cm_driver_03_twelve_pillars
  - cm_driver_04_naming_things
  - p07_cc_video_series
  - kc_universal_llm_techniques
---

## Strategy

Self-paced curriculum ordered by conceptual dependency depth, not Bloom level, so each tier can
enter the same 10-episode arc and receive tier-appropriate depth. Warmup = Episode 01 (10% of arc)
-- zero prerequisites, analogy-heavy. Episodes 02-09 form the core progression. Episode 10
(capstone) is the annealing gate: completion requires all upstream concepts active in working
memory.

| Property | Value |
|----------|-------|
| Strategy type | self_paced |
| Warmup | Ep 01 (entry, no prereqs) |
| Core | Ep 02-09 (dependency-ordered) |
| Annealing / capstone | Ep 10 (all-prior required) |
| Tier mixing | All tiers share 10 concepts; depth differentiates, not sequence |
| Format per episode | video_10min, ~1500 words, 8-segment timing template |

## Data Sources

| Episode | Concept | Seed Content | Tier Variants | Prereqs |
|---------|---------|--------------|---------------|---------|
| Ep 01 | What is CEXAI | -- | D/M/A | none |
| Ep 02 | 8F Pipeline | [[cm_driver_01_structured_thinking]] | D/M/A | Ep 01 |
| Ep 03 | 12 Pillars | [[cm_driver_03_twelve_pillars]] | D/M/A | Ep 01 |
| Ep 04 | Kinds (300+) | [[cm_driver_04_naming_things]] | D/M/A | Ep 01 |
| Ep 05 | Nuclei / 7 Sins | [[cm_driver_02_seven_sins]] | D/M/A | Ep 01 |
| Ep 06 | CLI Tools (150+) | -- | D/M/A | Ep 02 |
| Ep 07 | Git = Intelligence | -- | D/M/A | Ep 04 |
| Ep 08 | Exchange (the X) | -- | D/M/A | Ep 07 |
| Ep 09 | Multi-Runtime | -- | D/M/A | Ep 02 |
| Ep 10 | Build Your JARVIS | all prior | D/M/A | all |

Mixing ratios by phase (see Schedule):

| Phase | Driver % | Mechanic % | Architect % | Focus |
|-------|----------|------------|-------------|-------|
| P1 (warmup) | 70 | 20 | 10 | Analogy-first onboarding |
| P2 (core) | 40 | 40 | 20 | Balanced concept depth |
| P3 (capstone) | 20 | 40 | 40 | Build + evaluate bias |

## Difficulty Progression

Metric: Bloom taxonomy level (1=Remember -> 6=Create). Measurable via exercise type per episode.

| Episode | Bloom Floor | Bloom Ceiling | Driver Exercise | Mechanic Exercise | Architect Exercise |
|---------|-------------|---------------|-----------------|-------------------|--------------------|
| Ep 01 | 1 Remember | 2 Understand | Describe CEXAI in 1 sentence | Map CEX to 3 known tools | Position CEX in org AI strategy |
| Ep 02 | 2 Understand | 3 Apply | Label 8F steps on diagram | Run 8F on a real task | Audit a pipeline for 8F gaps |
| Ep 03 | 2 Understand | 3 Apply | Match pillar to drawer analogy | Route 3 artifacts to correct pillar | Design cross-pillar dependency graph |
| Ep 04 | 1 Remember | 4 Analyze | Name 5 kind examples | Write a valid kind frontmatter | Analyze kind taxonomy coverage gap |
| Ep 05 | 2 Understand | 3 Apply | Assign sin lens to role | Write nucleus dispatch rule | Design multi-nucleus sin composition |
| Ep 06 | 3 Apply | 4 Analyze | Run 1 CLI command | Chain 3 CLI tools in pipeline | Build custom tool wrapper |
| Ep 07 | 2 Understand | 4 Analyze | Explain commit as memory | Git-log as knowledge retrieval | Design git-based intelligence lifecycle |
| Ep 08 | 3 Apply | 5 Evaluate | Describe the X concept | Publish one typed artifact | Evaluate exchange liquidity for a kind |
| Ep 09 | 3 Apply | 5 Evaluate | List 4 runtimes | Switch runtime in config | Architect sovereignty policy |
| Ep 10 | 4 Analyze | 6 Create | Clone + run JARVIS template | Wire 8F + 3 nuclei end-to-end | Ship production-ready AI brain |

Progression: episodes are difficulty-neutral within a tier (same sequence, different depth target).
Cross-tier difficulty jumps at Bloom 4 (Analyze) -- this is the Mechanic/Architect boundary.

## Universal Application Objective (v2.0, 2026-05-02)

Each Driver-tier episode now carries a second Bloom objective alongside the
CEXAI-specific one: **transfer the technique to any LLM stack**. This is the
v2 podcast layer documented in [[kc_universal_llm_techniques]] and audited via
the redundancy-cut policy in [[INDEX]].

The CEXAI-specific objective targets `Apply` -- run the move on the CEXAI repo.
The universal application objective targets `Analyze` (Driver) or `Evaluate`
(Mechanic) or `Create` (Architect) -- transfer the move to a different stack
the listener owns.

| Episode | CEXAI Objective (Apply) | Universal Application Objective | Bloom Stretch |
|---------|--------------------------|----------------------------------|---------------|
| Ep01 | Describe CEXAI as your AI brain | -- (anchor episode, no transfer pair) | 2 Understand |
| Ep02 | Identify 8F functions in a real run | Design one prompt with documented open variables | 4 Analyze |
| Ep03 | Map an artifact to its pillar | Sketch a fractal filing convention for any LLM project | 4 Analyze |
| Ep04 | Write a valid kind frontmatter | Codify one reusable template contract for your domain | 4 Analyze |
| Ep05 | Match nucleus to sin lens | Author 3 prompt variants with distinct lenses | 4 Analyze |
| Ep06 | Run cex_doctor.py | Audit your stack for zero-token automation candidates | 4 Analyze |
| Ep07 | Commit one labeled artifact | Stand up a 3-primitive persistence architecture (commit + frontmatter + retrieval) | 5 Evaluate |
| Ep08 | Read a CEXAI knowledge_card | Attach schema + version + quality to one of your artifacts | 4 Analyze |
| Ep09 | Switch nucleus_models.yaml | Refactor one prompt to runtime-agnostic form | 4 Analyze |
| Ep10 | Clone and run /mission | Write the one-page convention spec your stack will boot from | 6 Create |

Assessment hook (Driver): each episode's recall quiz now includes one
"transfer" question -- "describe the same technique applied to a stack other
than CEXAI" -- scored on whether the answer references the universal layer
and not the CEXAI implementation alone. This makes the universal layer
testable at the Driver tier without requiring code execution.

## Schedule

Episode timing template (all 10 episodes, all tiers):

| Segment | Time | Content |
|---------|------|---------|
| HOOK | 0:00-0:30 | Pattern interrupt -- one surprising fact |
| PROBLEM | 0:30-1:30 | Pain this concept solves |
| CONCEPT | 1:30-3:00 | Core explanation with tier-appropriate analogy |
| DEMO | 3:00-5:00 | Live demo or real artifact shown |
| DEEP DIVE | 5:00-7:00 | Mechanic/Architect layer; Driver = reinforcement |
| EXERCISE | 7:00-8:30 | Tier-differentiated exercise (see Difficulty table) |
| RECAP | 8:30-9:30 | 3-point summary |
| CTA | 9:30-10:00 | Next episode + tier upgrade prompt |

Phase schedule:

| Phase | Episodes | Bloom Target | Duration | Gate |
|-------|----------|-------------|----------|------|
| P1 Warmup | Ep 01 | Remember-Understand | 1 episode | None -- open entry |
| P2 Core | Ep 02-09 | Apply-Analyze | 8 episodes | Ep 02 quiz >= 70% to unlock Ep 06 |
| P3 Capstone | Ep 10 | Analyze-Create | 1 episode | All Ep 01-09 completed |

Annealing: Driver analogy density decreases from 80% (Ep 01) to 30% (Ep 10).
Technical depth increases linearly. Architect tier runs inverse: 20% analogy from Ep 01.

## Checkpoints

| Checkpoint | Episode | Tier | Method | Pass Threshold | Action on Fail |
|------------|---------|------|--------|---------------|----------------|
| Entry gate | Ep 01 end | All | 3-question recall quiz | 2/3 | Rewatch Ep 01 |
| 8F gate | Ep 02 end | M/A | Label all 8 functions | 7/8 | Review F-cards |
| Taxonomy gate | Ep 04 end | All | Kind classification exercise | 80% | Ep 03+04 recap |
| CLI gate | Ep 06 end | M/A | Run 3-command pipeline | Pass/Fail | CLI reference module |
| Git gate | Ep 07 end | All | 3-commit sequence exercise | Pass | Git quick-ref |
| Capstone gate | Ep 10 end | All | Build submission | Rubric >= 8.0 | Revision loop (max 2) |
| Certification | Ep 10 end | A | Peer review + council | Score >= 9.0 | Revision + resubmit |

## Learning Paths

Three recommended paths; all use the same 10 episodes in different priority orderings:

| Path | Sequence | Best For | Est. Time |
|------|----------|----------|-----------|
| Sequential | 01->02->03->04->05->06->07->08->09->10 | First-timers, Driver tier | 100 min |
| Concept-First | 01->04->03->05->02->07->08->06->09->10 | Developers, Mechanic tier | 100 min |
| Build-First | 01->02->06->09->07->04->05->03->08->10 | CTOs, Architect tier | 100 min |

All paths share the same capstone gate (Ep 10). Recommended weekly cadence: 2 episodes/week
(5 weeks total). Episodes are standalone-watchable; paths optimize retention, not access.

## Assessment Strategy

| Tier | Method | Frequency | Automated | Pass Threshold |
|------|--------|-----------|-----------|---------------|
| Driver | Recall quiz (3 questions per episode) | Per episode | Yes | 2/3 |
| Mechanic | Application exercise (code/CLI/config) | Per episode | Partial | Pass/Fail + rubric |
| Architect | Evaluate + Create submissions | Ep 02, 04, 06, 10 | No (peer review) | Rubric >= 8.0 |

## Certification Path (Architect Tier Only)

| Step | Requirement | Tool |
|------|-------------|------|
| 1. Complete all 10 episodes | 100% watch + gate pass | Platform tracker |
| 2. Submit capstone artifact | kind=agent + 8F trace | cex_compile.py |
| 3. Peer review pass | 2 Architect peers, rubric >= 8.0 | cex_score.py |
| 4. Council review (optional) | Cross-provider consensus >= 8.5 | F7c COUNCIL |
| 5. Certificate issued | Signed artifact + git tag | cex_compile.py --certify |

Certification is version-locked to CEXAI v1.x. Re-certification required on major version bump.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[cm_driver_01_structured_thinking]] | upstream seed (Ep 02) | 0.72 |
| [[cm_driver_02_seven_sins]] | upstream seed (Ep 05) | 0.72 |
| [[cm_driver_03_twelve_pillars]] | upstream seed (Ep 03) | 0.71 |
| [[cm_driver_04_naming_things]] | upstream seed (Ep 04) | 0.70 |
| [[bld_architecture_curriculum_config]] | builder ISO | 0.36 |
| [[bld_orchestration_curriculum_config]] | builder ISO | 0.35 |
| [[bld_output_curriculum_config]] | builder ISO | 0.34 |
