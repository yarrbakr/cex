---
id: kc_free_education_landscape
kind: knowledge_card
pillar: P01
nucleus: n01
title: "Free Education Landscape -- AI Agents, LLM Frameworks, Knowledge Management (2025-2026)"
version: 1.0.0
created: "2026-04-29"
updated: "2026-04-29"
author: n01_intelligence
domain: competitive_education
quality: null
tags: [landscape, competitive, education, free, courses, youtube, gap_analysis, video_series]
tldr: "8-domain scan of free AI education (2025-2026). 50+ resources mapped. 7 structural gaps identified where CEXAI's 30 roteiros have zero competition."
density_score: 0.92
related:
  - spec_cexai_infoproduct_video_series
  - p07_cc_video_series
  - kc_cex_positioning_statement
  - p01_kc_cex_as_digital_asset
  - p11_cm_cexai_monetization
---

# Free Education Landscape: AI Agents, LLM Frameworks, Knowledge Management

## Purpose

Map the free educational content available online (April 2026) across 8 domains relevant to CEXAI's 30-roteiro video series. Identify what is taught, what is missed, and where CEXAI has maximum differentiation. This KC informs episode scripting, positioning, and commercial CTAs.

---

## Domain 1: How to Build AI Agents

### Top Resources

| Resource | Provider | Format | Duration | Level | URL |
|----------|----------|--------|----------|-------|-----|
| AI Agents Course | Hugging Face | Interactive notebooks | 4-6 hrs | Intermediate | https://huggingface.co/learn/agents-course |
| Multi-AI Agent Systems with CrewAI | DeepLearning.AI | Video + labs | 3 hrs | Intermediate | https://www.deeplearning.ai/short-courses/multi-ai-agent-systems-with-crewai/ |
| AI Agents in LangGraph | DeepLearning.AI | Video + labs | 2-3 hrs | Intermediate | https://www.deeplearning.ai/short-courses/ |
| Building AI Agents and Agentic Workflows | IBM / Coursera | Video + projects | 27 hrs (3x9) | Beginner | https://www.coursera.org/specializations/building-ai-agents-and-agentic-workflows |
| AI Agents & Agentic AI in Python | Vanderbilt / Coursera | Hands-on coding | 2 hrs | Beginner | https://www.coursera.org/specializations/ai-agents-python |
| A2A: The Agent2Agent Protocol | DeepLearning.AI + Google | Video + labs | 2 hrs | Advanced | https://www.deeplearning.ai/short-courses/a2a-the-agent2agent-protocol/ |

### Quality Assessment

- **Strengths**: Abundant supply. Framework-specific (CrewAI, LangGraph, AutoGen). Hands-on labs with real code. Free auditing on Coursera.
- **Weaknesses**: Framework-locked (learn CrewAI OR LangGraph, never both in same course). No course covers multi-framework composition. No governance layer. No quality gates on agent outputs.
- **Production quality**: DeepLearning.AI is polished (studio video, Jupyter notebooks). Hugging Face is raw but deep. Coursera varies by instructor.

### What They MISS

1. No typed artifact system -- agents produce "stuff", not governed outputs
2. No quality pipeline (8F equivalent) -- build it, ship it, hope it works
3. No taxonomy for what agents produce -- every output is untyped text
4. No multi-runtime sovereignty -- locked to one provider (OpenAI, Anthropic, or Google)
5. No sin lens / personality architecture -- agents have "roles" but no behavioral framework

---

## Domain 2: Prompt Engineering (Structured Courses)

### Top Resources

| Resource | Provider | Format | Duration | Level | URL |
|----------|----------|--------|----------|-------|-----|
| ChatGPT Prompt Engineering for Developers | DeepLearning.AI + OpenAI | Video | 1 hr | Beginner | https://www.deeplearning.ai/short-courses/chatgpt-prompt-engineering-for-developers/ |
| Prompt Engineering for ChatGPT | Vanderbilt / Coursera | Video + quizzes | 18 hrs | Beginner | https://www.coursera.org/learn/prompt-engineering |
| Prompt Engineering Basics | IBM / Coursera | Video | 3 hrs | Beginner | https://www.coursera.org/courses?query=prompt+engineering |
| Essentials of Prompt Engineering | AWS | Video | <1 hr | Beginner | AWS SkillBuilder |
| Prompt Engineering for ChatGPT | Great Learning | Video + cert | 2 hrs | Beginner | https://www.mygreatlearning.com/academy/learn-for-free/courses/prompt-engineering-for-chatgpt |

### Quality Assessment

- **Strengths**: Andrew Ng + Isa Fulford course is gold standard (concise, practical). Vanderbilt course is the most comprehensive free option. AWS course is efficient for executives.
- **Weaknesses**: All teach prompt writing as a standalone skill. None connect prompts to a reasoning pipeline. None teach prompt compilation (user intent -> system prompt -> structured output). None address prompt governance or version control.
- **Production quality**: DeepLearning.AI is studio-grade. Coursera is professional. Great Learning is adequate.

### What They MISS

1. No prompt-as-infrastructure concept -- prompts treated as disposable, not versioned assets
2. No prompt compilation pipeline (CEXAI's F1 CONSTRAIN -> F6 PRODUCE)
3. No builder pattern (CEXAI's 12 ISOs per kind -- prompt_template is just one of 301 kinds)
4. No taxonomy of prompt types (system_prompt vs prompt_template vs chain vs context_window_config)
5. No quality scoring for prompts -- no 5D evaluation, no peer review, no council

---

## Domain 3: AI Knowledge Management

### Top Resources

| Resource | Provider | Format | Level | URL |
|----------|----------|--------|-------|-----|
| LLM Wiki / Knowledge Base | Andrej Karpathy (gist) | Text (GitHub Gist) | Advanced | https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f |
| Self-hosted LLM + Logseq PKM | XDA Developers | Article | Intermediate | https://www.xda-developers.com/self-hosted-llm-with-logseq-personal-knowledge-management-system/ |
| AI Second Brain | Tiago Forte / Forte Labs | Blog + course (paid) | Beginner | https://fortelabs.com/blog/introducing-the-ai-second-brain/ |
| AI Knowledge Base Guide 2026 | Zendesk | Article | Beginner | https://www.zendesk.com/service/help-center/ai-knowledge-base/ |
| LLM Knowledge Bases Explained | DAIR.AI Academy | Blog | Intermediate | https://academy.dair.ai/blog/llm-knowledge-bases-karpathy |

### The Karpathy Pattern (April 2026 -- hot topic)

Andrej Karpathy published a GitHub Gist (5,000+ stars in days) describing a 3-layer architecture:
- **raw/** -- immutable source documents (papers, clippings, notes)
- **wiki/** -- LLM-compiled markdown pages (summaries, concept pages, backlinks)
- **CLAUDE.md** -- schema file that tells the LLM how to organize the wiki

Key insight: the LLM acts as a **compiler**, not a search engine. It reads raw sources and writes structured wiki pages. This is remarkably close to CEXAI's architecture (P01_knowledge + cex_compile.py + frontmatter schemas).

### Quality Assessment

- **Strengths**: Karpathy's pattern resonates strongly (markdown + LLM + local-first). Forte Labs has massive audience from "Building a Second Brain" book. Enterprise tools (Zendesk, Brainfish) have commercial gravity.
- **Weaknesses**: Karpathy's pattern is a gist, not a course. No video tutorials. No structured curriculum. Forte's AI Second Brain is paid ($499+). Enterprise tools teach product features, not methodology.

### What They MISS

1. **No typing system** -- Karpathy's wiki is flat markdown. No kind taxonomy. No 301 types. Every page is just "a page"
2. **No pillar architecture** -- no P01-P12 domain organization. Files go in wiki/ as a single flat namespace
3. **No quality gates** -- no F7 GOVERN. The LLM writes, nobody reviews
4. **No multi-nucleus architecture** -- single LLM does everything (no specialization by domain)
5. **No compilation pipeline** -- no frontmatter validation, no wikilink resolution, no cross-reference integrity
6. **No exchange mechanism** -- knowledge stays personal, no marketplace, no collective intelligence
7. **Nobody teaches HOW to build this systematically** -- Karpathy shared the concept, not a curriculum

**This is CEXAI's single largest gap opportunity.** Karpathy proved the appetite. Nobody is teaching the methodology. CEXAI's 30 roteiros can own "How to build a typed knowledge system" as a category.

---

## Domain 4: RAG (Retrieval Augmented Generation)

### Top Resources

| Resource | Provider | Format | Duration | Level | URL |
|----------|----------|--------|----------|-------|-----|
| Complete RAG Tutorial 2026 | James Briggs / YouTube | Video | 2+ hrs | Intermediate | https://www.youtube.com/watch?v=vT-DpLvf29Q |
| Introduction to RAG | Great Learning | Video + cert | 1.5 hrs | Beginner | https://www.mygreatlearning.com/academy/learn-for-free/courses/introduction-to-rag |
| Learn RAG | Boot.dev | Interactive (75 lessons) | 10+ hrs | Intermediate | https://www.boot.dev/courses/learn-retrieval-augmented-generation |
| Building RAG Agents for LLMs | NVIDIA | Lab-based | 4-6 hrs | Advanced | NVIDIA DLI |
| RAG on Coursera | DeepLearning.AI | Video + labs | 2 hrs | Intermediate | https://www.coursera.org/learn/retrieval-augmented-generation-rag |

### Quality Assessment

- **Strengths**: James Briggs (Pinecone/Aurelio) is the de facto RAG educator. Boot.dev is the most hands-on (75 lessons, build from scratch). NVIDIA adds enterprise credibility with GPU acceleration.
- **Weaknesses**: All focus on the R (retrieval) and G (generation). Nobody teaches the A (augmentation) as a systematic knowledge architecture. Vector databases are treated as commodity infrastructure, not knowledge pillars.

### What They MISS

1. RAG assumes unstructured documents -- no typed artifact retrieval
2. No knowledge lifecycle (create -> version -> evolve -> retire)
3. No quality scoring on retrieved context (CEXAI's F3c GROUND with confidence scores)
4. No compilation step between retrieval and generation
5. No sovereignty -- all tutorials assume cloud vector databases (Pinecone, Weaviate)

---

## Domain 5: Multi-Agent Systems

### Top Resources

| Resource | Provider | Format | Duration | Level | URL |
|----------|----------|--------|----------|-------|-----|
| Agentic AI with LangGraph, CrewAI, AutoGen, BeeAI | IBM / Coursera | Video + labs | 10 hrs | Intermediate | https://www.coursera.org/learn/agentic-ai-with-langgraph-crewai-autogen-and-beeai |
| Multi AI Agent Systems with CrewAI | DeepLearning.AI | Video | 3 hrs | Intermediate | https://www.deeplearning.ai/short-courses/multi-ai-agent-systems-with-crewai/ |
| LangGraph vs CrewAI vs AutoGen Guide | DEV Community | Article | -- | Intermediate | https://dev.to/pockit_tools/langgraph-vs-crewai-vs-autogen-the-complete-multi-agent-ai-orchestration-guide-for-2026-2d63 |
| Agentic AI Bootcamp (LangGraph + CrewAI + MCP) | Udemy | Video | 15+ hrs | Intermediate | https://www.udemy.com/course/agentic-ai-bootcamp-build-ai-agents/ (paid) |

### Quality Assessment

- **Strengths**: IBM's Coursera course covers 4 frameworks side-by-side (unique). DeepLearning.AI's CrewAI course is the most practical. Comparison articles help with framework selection.
- **Weaknesses**: All teach framework APIs. None teach multi-agent architecture principles. No course covers agent composition patterns (crew vs swarm vs grid). No governance across agents.

### What They MISS

1. **No behavioral architecture** -- agents have "roles" but no sin lens, no personality framework
2. **No dispatch protocol** -- how does an orchestrator decide which agent gets which task?
3. **No consolidation pattern** -- what happens after agents finish? Who validates? Who merges?
4. **No cross-runtime agents** -- all tutorials assume single provider (OpenAI OR Anthropic OR Google)
5. **No quality gates across agent outputs** -- build, ship, hope
6. **No composable crew patterns** (CEXAI's crew_template + role_assignment + team_charter)

---

## Domain 6: LLM CLI Tools

### Top Resources

| Resource | Provider | Format | Level | URL |
|----------|----------|--------|-------|-----|
| Agentic Coding Tools Setup Guide | iKangai | Article | Intermediate | https://www.ikangai.com/agentic-coding-tools-explained-complete-setup-guide-for-claude-code-aider-and-cli-based-ai-development/ |
| Claude Code CLI Tutorial | DataCamp | Article + code | Intermediate | https://www.datacamp.com/tutorial/claude-code-cli |
| Getting Started with Claude Code | Paul Goldsmith-Pinkham | Substack | Beginner | https://paulgp.substack.com/p/getting-started-with-claude-code |
| Agentic CLI Tools Compared | AIM | Article | Intermediate | https://aimultiple.com/agentic-cli |
| Aider Documentation | Aider.chat | Text + video | Intermediate | https://aider.chat/ |

### Quality Assessment

- **Strengths**: DataCamp and AIM provide practical comparisons. Aider has excellent documentation. Claude Code docs are comprehensive.
- **Weaknesses**: All content is articles or documentation. No structured video course exists for CLI-based AI tools. No curriculum. No progressive learning path. Everything is "setup guide" or "comparison", never "how to build a system with CLI tools".

### What They MISS

1. **No video courses exist** -- this entire category is articles and docs. Zero structured video education
2. **No tool composition** -- tutorials show 1 tool. Nobody teaches chaining 150+ tools into pipelines
3. **No CLI-as-infrastructure concept** -- tools treated as utilities, not as a composable system
4. **No governance over CLI outputs** -- run a command, get text, done
5. **No multi-runtime CLI usage** -- nobody teaches switching between Claude/GPT/Gemini/Ollama from CLI

**Strong gap for CEXAI Ep06 (CLI Tools).** No competitor has video content here.

---

## Domain 7: AI for Entrepreneurs (Non-Technical)

### Top Resources

| Resource | Provider | Format | Duration | Level | URL |
|----------|----------|--------|----------|-------|-----|
| AI for SMEs Course | IOE / Microsoft | Self-paced | 3-5 hrs | Beginner | https://www.ioe-emp.org/news/details/new-free-ai-course-for-small-and-medium-enterprises |
| AI Innovation & Entrepreneurship | Coursera | Video + quizzes | 12 hrs | Beginner | https://www.coursera.org/specializations/ai-innovation-and-entrepreneurship |
| Make AI Work for You | Grow with Google | In-person + online | 2 hrs | Beginner | https://grow.google/ai-for-small-businesses/ |
| AI and Career Empowerment Certificate | Univ. of Maryland | Online | 5 hrs | Beginner | https://www.rhsmith.umd.edu/programs/executive-education/learning-opportunities-individuals/free-online-certificate-artificial-intelligence-and-career-empowerment |
| 11 Free AI Courses for Business | Inc. Magazine | Curated list | Varies | Beginner | https://www.inc.com/chris-morris/11-free-ai-courses-that-can-help-you-start-a-business/91320219 |

### Quality Assessment

- **Strengths**: Google and Microsoft bring brand credibility. IOE course is practical for SMEs. University of Maryland offers a free certificate.
- **Weaknesses**: All teach "how to USE AI tools" (ChatGPT, Copilot, Gemini). None teach how to BUILD a knowledge system. None teach AI as an organizational asset. All are consumption-oriented, not creation-oriented.

### What They MISS

1. **No "AI brain" concept** -- no course teaches building a persistent, typed knowledge system
2. **No asset framing** -- AI is a tool, not an investment. Nobody values AI outputs as digital assets
3. **No sovereignty concept** -- all courses assume cloud AI. Nobody teaches owning your AI knowledge
4. **No methodology** -- learn button clicks, not reasoning frameworks (8F equivalent)
5. **No compound knowledge** -- use AI today, start over tomorrow. No persistence, no evolution

---

## Domain 8: AI as Digital Asset / AI as Investment

### Top Resources

| Resource | Provider | Format | Level | URL |
|----------|----------|--------|-------|-----|
| AI Second Brain | Forte Labs | Blog + paid course | Beginner | https://fortelabs.com/blog/introducing-the-ai-second-brain/ |
| Intelligence-as-Asset Thesis | CEXAI (internal) | Whitepaper | Advanced | docs/WHITEPAPER.md |
| Data Asset Valuation Model (GenAI) | PMC / Academic | Paper | Academic | https://pmc.ncbi.nlm.nih.gov/articles/PMC12360564/ |
| AI Knowledge Base Guide 2026 | Brainfish | Article | Beginner | https://www.brainfishai.com/blog/ai-knowledge-base-the-ultimate-guide-for-2026 |

### Quality Assessment

- **Strengths**: Forte Labs has massive brand recognition from "Building a Second Brain" (1M+ copies). Academic papers provide valuation frameworks (ASC 350, IAS 38).
- **Weaknesses**: Forte's AI Second Brain is paid ($499+) and product-focused, not methodology-focused. Academic papers are inaccessible to practitioners. Nobody connects "AI outputs" to "business asset valuation".

### What They MISS

1. **Nobody positions AI OUTPUTS as assets** -- the entire industry frames AI as infrastructure investment ($500B+ capex in 2026). Zero courses frame the KNOWLEDGE PRODUCED by AI as a tradeable, appreciating asset
2. **No valuation methodology for AI knowledge** -- accounting standards (ASC 350, IAS 38) exist for intangible assets, but nobody applies them to AI-generated knowledge bases
3. **No exchange/marketplace concept** -- npm for code, HuggingFace for models, but nothing for typed knowledge artifacts
4. **No compound intelligence thesis** -- every save makes you smarter? Nobody teaches this
5. **CEXAI is literally the only entity articulating this position** -- the intelligence-as-asset thesis, the exchange marketplace, the collective cognition protocol

**This is CEXAI's most defensible moat.** Ep07 (Git = Intelligence) and Ep08 (Exchange) have zero competitors.

---

## YouTube Channel Analysis

### Channels Reviewed

| Channel | Subscribers (approx) | Focus | Frequency | Format | CEXAI Overlap |
|---------|---------------------|-------|-----------|--------|---------------|
| **AI Jason** (@AIJasonZ) | 250K+ | AI products, experiments, app building | Weekly | 10-15 min tutorials | Medium -- agent building, no knowledge systems |
| **Matt Williams** (@technovangelist) | 50K+ | Ollama, local LLMs, model context | Bi-weekly | 10-30 min deep dives | High -- local runtime, Ollama specifics |
| **Sam Witteveen** (@samwitteveenai) | 100K+ | LangChain, agents, smolagents, Google ML | Weekly | 15-30 min code walkthroughs | Medium -- agent frameworks, no governance |
| **James Briggs** (@jamesbriggs) | 300K+ | RAG, vector databases, Pinecone, LangChain | Weekly | 15-45 min tutorials | Low-Medium -- RAG only, no typed knowledge |
| **Dave Ebbelaar** (@daveebbelaar) | 200K+ | AI freelancing, data engineering, practical AI | Weekly | 10-20 min practical | Low -- business focus, no knowledge architecture |
| **Prompt Engineering** (@engineerprompt) | 100K+ | Prompt techniques, ChatGPT, no-code AI | 2-3x/week | 5-15 min tips | Low -- surface-level prompt tips |

### Channel Gap Summary

| What They Teach | What They Don't Teach |
|-----------------|----------------------|
| How to use frameworks (LangChain, CrewAI) | How to build a knowledge system |
| How to write prompts | How to compile prompts into pipelines |
| How to build RAG | How to type and govern retrieved knowledge |
| How to run local models (Ollama) | How to orchestrate across 4 runtimes |
| How to build agents | How to make agents produce typed, scored artifacts |
| How to freelance with AI | How to value AI outputs as assets |

None of these channels teach:
- Typed artifact taxonomies
- Quality gates / governance pipelines
- Multi-runtime sovereignty
- Knowledge as appreciating asset
- Builder patterns (12 ISOs per kind)
- Nucleus architecture (specialized agents with sin lenses)

---

## Gap Analysis: The 7 Structural Gaps

### Gap 1: Typed Knowledge Systems (ZERO competitors)

**What exists**: Flat markdown wikis (Karpathy), unstructured Obsidian vaults, enterprise KB tools (Zendesk, Notion).
**What's missing**: A taxonomy of knowledge types. Nobody teaches that a knowledge_card is different from a context_doc is different from an entity_memory. Nobody has 301 kinds.
**CEXAI episodes**: Ep04 (Kinds), Ep07 (Git = Intelligence)
**Differentiation**: Absolute. Nobody else has a typed knowledge taxonomy, let alone teaches it.

### Gap 2: Reasoning Pipeline as Mandatory Protocol (ZERO competitors)

**What exists**: "Chain of thought" prompting. DSPy prompt optimization. Agentic loops (ReAct, reflexion).
**What's missing**: A universal, mandatory reasoning protocol that applies to EVERY task (not just coding, not just research). 8F runs on marketing copy, pricing strategy, knowledge cards, and code equally.
**CEXAI episodes**: Ep02 (8F Pipeline)
**Differentiation**: Strong. DSPy is closest but is a Python library, not a methodology. 8F is framework-agnostic.

### Gap 3: Multi-Runtime Sovereignty (WEAK competitors)

**What exists**: Matt Williams teaches Ollama. Cloud courses teach one provider. LiteLLM exists as a proxy.
**What's missing**: A unified architecture where the SAME knowledge system runs on Claude, GPT, Gemini, AND Ollama with a single config change. Nobody teaches sovereignty as a first-class concern.
**CEXAI episodes**: Ep09 (Multi-Runtime)
**Differentiation**: Strong. LiteLLM is infrastructure; CEXAI teaches the architecture.

### Gap 4: Quality Governance for AI Outputs (WEAK competitors)

**What exists**: AIGP certification (enterprise compliance). EU AI Act governance. LLM-as-judge papers.
**What's missing**: A practical, per-artifact quality pipeline. Structural gates (frontmatter valid? density met? size within bounds?). 5D scoring. Council cross-provider review. Nobody teaches this at the practitioner level.
**CEXAI episodes**: Ep02 (8F -- F7 GOVERN), Ep06 (CLI Tools -- cex_doctor.py)
**Differentiation**: Strong. Enterprise governance frameworks are top-down policy; CEXAI's is bottom-up per-artifact.

### Gap 5: Intelligence-as-Asset Economics (ZERO competitors)

**What exists**: Forte Labs "Building a Second Brain" (personal productivity). Corporate AI investment analysis (Morgan Stanley, Goldman Sachs).
**What's missing**: The thesis that AI-produced knowledge is an appreciating asset with compounding returns. That every git commit increases the value of your "AI brain". That typed artifacts can be traded on a marketplace. Nobody frames AI outputs through an investment lens.
**CEXAI episodes**: Ep07 (Git = Intelligence), Ep08 (Exchange)
**Differentiation**: Absolute. CEXAI coined this position. Zero competitors.

### Gap 6: Builder Patterns / 12-Pillar Architecture (ZERO competitors)

**What exists**: CrewAI has roles. LangGraph has nodes. AutoGen has conversation patterns.
**What's missing**: A 12-pillar domain model where every artifact has a home. Builder archetypes with 12 ISOs each. Convention-over-configuration for AI outputs. Nobody teaches organizational architecture for AI-produced content.
**CEXAI episodes**: Ep03 (12 Pillars), Ep04 (Kinds), Ep05 (Nuclei)
**Differentiation**: Absolute. This is CEXAI's core innovation.

### Gap 7: Systematic Video Education for CLI-AI Workflows (ZERO competitors)

**What exists**: Blog posts comparing Claude Code vs Aider vs Cursor. Documentation. Setup guides.
**What's missing**: A structured video course teaching how to compose CLI tools into production workflows. 150+ tools chained with governance. Nobody has video content in this space.
**CEXAI episodes**: Ep06 (CLI Tools)
**Differentiation**: First-mover. No video course exists for this topic.

---

## Competitive Positioning Matrix

| CEXAI Episode | Closest Free Competitor | CEXAI Advantage |
|---------------|------------------------|-----------------|
| Ep01 What is CEXAI | Generic "What is AI" (thousands) | Unique product, no direct competitor |
| Ep02 8F Pipeline | DSPy docs, Chain-of-Thought papers | Methodology vs library; universal vs code-only |
| Ep03 12 Pillars | Enterprise architecture courses | Practical 12-domain model vs abstract frameworks |
| Ep04 Kinds (300+) | Karpathy's LLM Wiki (flat markdown) | 301 typed kinds vs untyped pages |
| Ep05 Nuclei / 7 Sins | CrewAI role tutorials | Sin lens + nucleus architecture vs simple roles |
| Ep06 CLI Tools | Blog posts, no video | First structured video course in this space |
| Ep07 Git = Intelligence | Forte Labs (paid, $499) | Free + deeper + asset thesis + git-native |
| Ep08 Exchange (the X) | npm/HuggingFace (code/models only) | Typed knowledge marketplace = new category |
| Ep09 Multi-Runtime | Matt Williams (Ollama only) | 4 runtimes unified vs single-provider tutorials |
| Ep10 Build Your JARVIS | Various "build an AI agent" tutorials | Complete system (typed + governed + sovereign) vs single agent |

---

## Recommendations for 30 Roteiros

### Maximum Differentiation Episodes (lead with these)

1. **Ep04 Kinds** -- Karpathy's LLM Wiki created massive appetite for structured knowledge. CEXAI's 301-kind taxonomy is the answer nobody else provides. Lead with "What Karpathy started, we finished."
2. **Ep07 Git = Intelligence** -- Zero competitors in the "intelligence-as-asset" framing. This is the most commercially defensible episode.
3. **Ep08 Exchange** -- New category creation. Nobody else talks about trading AI knowledge artifacts.
4. **Ep02 8F Pipeline** -- Closest thing to a "universal AI methodology" course. DSPy is the only weak competitor (library, not methodology).

### Moderate Differentiation Episodes (good but crowded neighbors)

5. **Ep05 Nuclei** -- CrewAI's role-based tutorials are close but lack the sin lens and behavioral framework.
6. **Ep06 CLI Tools** -- First-mover in video, but the topic is niche (developer-only audience).
7. **Ep09 Multi-Runtime** -- Strong value prop but small audience cares about sovereignty today.

### Lower Differentiation Episodes (need sharper hooks)

8. **Ep01 What is CEXAI** -- Must compete with thousands of "What is AI" videos. Hook must be specific: "AI is not a chatbot, it's a brain."
9. **Ep03 12 Pillars** -- Enterprise architecture is a known topic. Hook: "12 drawers, not 12 folders."
10. **Ep10 Build Your JARVIS** -- "Build an AI agent" is saturated. Hook: typed + governed + sovereign = different from every other tutorial.

### Content Strategy per Tier

| Tier | Competitive Density | Strategy |
|------|---------------------|----------|
| **Driver (FREE)** | HIGH -- competes with DeepLearning.AI, YouTube channels | Win on analogy quality + JARVIS vision. Emotional hook > technical depth |
| **Mechanic ($199-499)** | MEDIUM -- competes with Boot.dev, DataCamp, paid Coursera | Win on tool composition (150+ tools) + hands-on CLI. Nobody else chains this many tools |
| **Architect ($299-1999)** | LOW -- no direct competitors in typed knowledge architecture | Win on being the ONLY course teaching this. Price reflects category creation |

---

## Key Insight

The free education landscape for AI is enormous (800+ RAG courses on Class Central alone, 15+ free agent courses, dozens of prompt engineering resources). But it is **horizontally fragmented**: each course teaches one framework, one technique, one provider.

Nobody teaches a **vertical, integrated methodology** that spans:
- How to think (8F)
- How to organize (12 Pillars)
- How to type (301 Kinds)
- How to specialize (7 Nuclei)
- How to govern (Quality Gates)
- How to persist (Git as Memory)
- How to exchange (Marketplace)
- How to run anywhere (4 Runtimes)

CEXAI's 30 roteiros are not competing with any single free course. They are competing with the **absence of a unified methodology**. The gap is not "nobody teaches agents" -- the gap is "nobody teaches how to build an AI brain that compounds intelligence over time."

That is the positioning statement for the entire video series.

---

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[spec_cexai_infoproduct_video_series]] | upstream | 0.85 |
| [[p07_cc_video_series]] | upstream | 0.80 |
| [[kc_cex_positioning_statement]] | related | 0.65 |
| [[p01_kc_cex_as_digital_asset]] | related | 0.60 |
| [[p11_cm_cexai_monetization]] | related | 0.55 |
| [[kc_intelligence_as_asset]] | related | 0.50 |
| [[spec_cexai_rebrand]] | related | 0.40 |
