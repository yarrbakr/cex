# Use Cases

> What people actually build with CEXAI. Each entry: who it is for, the kinds involved, and the command to try it.

CEXAI is a typed knowledge system, not a single-purpose tool. The 7 nuclei + 12 pillars + 300+ kinds let you cover any LLM workflow that produces an artifact. This page maps the 14 most common use cases to the kinds, nuclei, and commands that ship them.

If your use case is not here yet, run `/mentor what kind do I use for <task>` -- the mentor walks you to the right kind.

---

## By domain

### Knowledge & Research (N01 + N04)

#### 1. Build a personal RAG knowledge base
Capture your domain knowledge as typed cards, indexed and searchable. Every card is a `knowledge_card` with frontmatter, sources, and a 9.0+ quality target.

- **Kinds**: `knowledge_card`, `rag_source`, `chunk_strategy`, `embedding_config`, `knowledge_index`
- **Nucleus**: N04 Knowledge (Knowledge Gluttony)
- **Try it**: `/build knowledge_card about <your topic>` then `python _tools/cex_index.py`

#### 2. Competitive intelligence (the meta-example)
This very repo's `_docs/audits/competitive_docs_audit_2026_05_02.md` was built by N01 Intelligence comparing CEXAI to 7 OSS frameworks. The output is a `competitive_matrix` kind.

- **Kinds**: `competitive_matrix`, `knowledge_card`, `citation`
- **Nucleus**: N01 Intelligence (Analytical Envy)
- **Try it**: `/dispatch n01 audit my project against <list of competitors>`

#### 3. Automated literature / paper review
Feed N01 a topic; it scans, summarizes, and produces a structured intelligence brief with sources cited.

- **Kinds**: `knowledge_card`, `research_pipeline`, `citation`
- **Nucleus**: N01 Intelligence
- **Try it**: `/dispatch n01 research <topic> -- produce a structured KC with 5+ sources`

---

### Marketing & Copy (N02)

#### 4. Brand-consistent ad copy and campaigns
Write copy that matches your bootstrapped brand voice. The `prompt_template` carries audience, tone, CTA constraints.

- **Kinds**: `prompt_template`, `tagline`, `system_prompt`
- **Nucleus**: N02 Marketing (Creative Lust)
- **Try it**: `/build prompt_template for Black Friday Instagram ad`

#### 5. Landing pages
Generate a complete responsive landing page (HTML + Tailwind + dark mode + a11y + SEO) from a 5-word brief. The 8F pipeline fills the spec gap.

- **Kinds**: `landing_page`
- **Nucleus**: N03 Engineering (with N02 brand input)
- **Try it**: `/build landing_page for my SaaS pricing page`

#### 6. Multi-platform content schedule
Plan a content calendar across Instagram, LinkedIn, blog, etc. Schedule kind + per-platform prompt templates.

- **Kinds**: `schedule`, `prompt_template`
- **Nucleus**: N02 Marketing
- **Try it**: `/mission build a 30-day content plan for product launch`

---

### Engineering & Builders (N03)

#### 7. Scaffold a custom agent
Generate an agent with personality, tools, fallback chain, and a deployable agent_card. Multi-runtime by default.

- **Kinds**: `agent`, `agent_card`, `personality`, `fallback_chain`
- **Nucleus**: N03 Engineering (Inventive Pride)
- **Try it**: `/build agent for sales automation`

#### 8. Add a new vertical nucleus (N08+)
Healthcare, fintech, edtech, legal -- any domain becomes a nucleus. The scaffolder generates the 9 required assets + 12-pillar fractal in one command.

- **Kinds**: `nucleus_def`, `agent_card`, `component_map`, `knowledge_card` (vocabulary)
- **Nucleus**: scaffolded fresh
- **Try it**: `python _tools/cex_new_nucleus.py 08 healthcare gluttony --dry-run`
- **Walkthrough**: `examples/08_new_nucleus_walkthrough/README.md`

#### 9. Custom workflow / pipeline
Define a multi-step process (research -> draft -> review -> publish) with quality gates and handoff rules.

- **Kinds**: `workflow`, `pipeline_template`, `crew_template`
- **Nucleus**: N03 Engineering or N07 Orchestrator
- **Try it**: `/build workflow for content review with 3-stage approval`

---

### Operations & Quality (N05)

#### 10. Quality gates and scoring rubrics
Define your own quality bar for any artifact kind. F7 GOVERN runs the rubric; below threshold blocks publication.

- **Kinds**: `quality_gate`, `scoring_rubric`, `llm_judge`, `benchmark`
- **Nucleus**: N05 Operations (Gating Wrath)
- **Try it**: `/build scoring_rubric for technical blog posts`

#### 11. CI/CD-style flywheel audits
Repo-wide governance: 109 health checks across 7 layers. Doc-vs-practice drift detection. Runs in seconds.

- **Kinds**: `audit_log`, `regression_check`, `lineage_record`
- **Nucleus**: N05 Operations
- **Try it**: `python _tools/cex_flywheel_audit.py audit`

#### 12. Cross-provider council scoring (anti-sycophancy)
Same scoring rubric runs against Claude + Gemini + Ollama; consensus and dissent surfaced. Blocks publication if divergence > 0.3.

- **Kinds**: `crew_template` (consensus process), `judge_config`
- **Nucleus**: N05 Operations
- **Try it**: `python _tools/cex_8f_runner.py "..." --council`
- **Walkthrough**: `examples/09_council_review/README.md`

---

### Commercial & Brand (N06)

#### 13. Pricing model and SaaS tier design
Free / Pro / Enterprise tier table with feature gating, annual discount, and revenue projections.

- **Kinds**: `content_monetization`, `pricing_strategy`
- **Nucleus**: N06 Commercial (Strategic Greed)
- **Try it**: `/dispatch n06 design 3-tier pricing for <product>, with annual discount`

#### 14. Brand bootstrapping
Configure CEXAI for your brand in ~6 questions; every artifact downstream matches your voice. Without this, output is generic.

- **Kinds**: `brand_config`, `tagline`, `system_prompt` (brand layer)
- **Nucleus**: N06 Commercial
- **Try it**: `/init`

---

### Orchestration (N07)

#### 15. Full mission lifecycle
Plan a multi-step goal, run guided decisions, dispatch nuclei in parallel waves, consolidate results. The end-to-end CEXAI capability.

- **Kinds**: `mission_plan`, `wave_schedule`, `decision_manifest`, `handoff`
- **Nucleus**: N07 Orchestrator (Orchestrating Sloth)
- **Try it**: `/mission build a complete product launch with research + copy + landing + pricing + tests`

#### 16. Composable crews (multi-role teams with handoffs)
4-role sequential crew (research -> copy -> design -> QA) for coherent deliverables. Parallel grids of crews when you need to ship N coherent packages at once.

- **Kinds**: `crew_template`, `role_assignment`, `team_charter`
- **Nucleus**: N07 Orchestrator
- **Try it**: `python _tools/cex_crew.py run product_launch --charter <charter.md> --execute`

---

## By starting kind

If you know the artifact type you want, jump directly:

| Kind | Pillar | Nucleus | Use case |
|---|---|---|---|
| `knowledge_card` | P01 | N04 / N01 | Document a fact, build a RAG asset |
| `competitive_matrix` | P11 | N01 | Side-by-side comparison vs alternatives |
| `prompt_template` | P03 | N02 / N03 | Reusable prompt with variables |
| `agent` | P02 | N03 | A specific autonomous agent |
| `agent_card` | P08 | N03 | Capability declaration for A2A protocol |
| `landing_page` | P05 | N03 | Conversion-optimized HTML page |
| `workflow` | P12 | N03 / N07 | Multi-step process with handoffs |
| `crew_template` | P12 | N07 | N-role team with topology (sequential / hierarchical / consensus) |
| `quality_gate` | P11 | N05 | Hard threshold for publishing |
| `scoring_rubric` | P07 | N05 | Per-dimension quality scoring |
| `mcp_server` | P04 | N05 | New tool integration via MCP |
| `entity_memory` | P10 | N04 | Long-lived facts about an entity |
| `content_monetization` | P11 | N06 | Pricing tiers + revenue model |
| `nucleus_def` | P02 | N03 | A new vertical nucleus (N08+) |

Full taxonomy: `.cex/kinds_meta.json` (300+ kinds). Browse via `python _tools/cex_query.py "<keyword>"`.

---

## By skill level

### First 5 minutes (no prior knowledge)
- Use case 1 (RAG card), 4 (ad copy), 5 (landing page), 14 (brand bootstrap)
- Mode: slash commands inside Claude Code
- Examples: `examples/01_hello_agent/`, `examples/02_build_artifact/`, `examples/07_podcast_walkthrough/`

### First hour (curious developer)
- Use case 7 (custom agent), 9 (workflow), 10 (quality gate), 12 (council)
- Mode: CLI tools (`cex_8f_runner.py`, `cex_doctor.py`)
- Examples: `examples/03_multi_nucleus_crew/`, `examples/04_knowledge_rag/`, `examples/09_council_review/`

### First day (system builder)
- Use case 8 (new vertical), 15 (mission), 16 (crews), 11 (flywheel audit)
- Mode: full repo + custom builders + crew authoring
- Examples: `examples/05_grid_mission/`, `examples/06_full_lifecycle/`, `examples/08_new_nucleus_walkthrough/`

---

## Add your use case

Have you built something with CEXAI? Add an entry above by:

1. Run `python _tools/cex_doctor.py` to confirm your artifact passes the quality gate
2. Add a row to the relevant section of this file with the same structure (Kinds / Nucleus / Try it)
3. Open a PR -- the `docs/` directory accepts community use cases

---

## See also

- [Quickstart](quickstart.md) -- 5-minute setup
- [Concepts](concepts.md) -- 8F, pillars, nuclei, kinds
- [Comparison](comparison.md) -- when to choose CEXAI vs other frameworks
- [CLI Reference](cli-reference.md) -- every command with examples
- [Examples](../examples/README.md) -- 9 runnable walkthroughs
