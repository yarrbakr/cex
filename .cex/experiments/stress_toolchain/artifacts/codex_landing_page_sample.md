---
id: lp_stress_sample
kind: landing_page
pillar: P05
title: "CEXAI Stress Test - Landing Page"
version: 1.0.0
created: 2026-04-29
updated: 2026-04-29
author: n07_orchestrator
quality: null
tags:
  - landing-page
  - stress-test
  - cexai
  - P05
  - frontend
  - conversion
stack: html-tailwind
sections_count: 8
responsive: true
dark_mode: true
a11y: AA
tldr: "CEXAI stress-test landing page: 8-section, Tailwind, mobile-first, conversion-optimized HTML page for CEXAI platform."
density_score: 0.87
seo:
  title: "CEXAI -- Cognitive Exchange AI"
  description: "CEXAI is an AI brain that turns every conversation into typed, governed, searchable knowledge assets. 300 kinds. 12 pillars. 8 nuclei."
  og_image: "https://picsum.photos/1200/630"
  canonical: "https://cexai.dev"
  json_ld_type: SoftwareApplication
design_tokens:
  colors:
    primary: "#6366f1"
    secondary: "#0ea5e9"
    accent: "#f59e0b"
    bg: "#0f0f23"
    text: "#f1f5f9"
    muted: "#64748b"
  fonts:
    heading: "Inter"
    body: "Inter"
    mono: "JetBrains Mono"
  radius: "0.5rem"
  shadow: "0 4px 32px rgba(99,102,241,0.15)"
sections:
  - id: hero
    type: hero
    has_cta: true
    responsive: true
  - id: problem
    type: problem
    has_cta: false
    responsive: true
  - id: solution
    type: solution
    has_cta: false
    responsive: true
  - id: features
    type: features
    has_cta: false
    responsive: true
  - id: how-it-works
    type: how-it-works
    has_cta: false
    responsive: true
  - id: pricing
    type: pricing
    has_cta: true
    responsive: true
  - id: faq
    type: faq
    has_cta: false
    responsive: true
  - id: footer
    type: footer
    has_cta: false
    responsive: true
related:
  - bld_schema_landing_page
  - landing-page-builder
  - bld_prompt_landing_page
  - kc_landing_page
  - bld_eval_landing_page
---

## Landing Page: CEXAI Stress Test

```html
<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>CEXAI -- Cognitive Exchange AI</title>
  <meta name="description" content="CEXAI is an AI brain that turns every conversation into typed, governed, searchable knowledge assets. 300 kinds. 12 pillars. 8 nuclei.">
  <meta property="og:title" content="CEXAI -- Cognitive Exchange AI">
  <meta property="og:description" content="300 kinds. 12 pillars. 8 nuclei. The AI brain that never forgets.">
  <meta property="og:image" content="https://picsum.photos/1200/630">
  <meta property="og:type" content="website">
  <meta name="twitter:card" content="summary_large_image">
  <script src="https://cdn.tailwindcss.com"></script>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "SoftwareApplication",
    "name": "CEXAI",
    "applicationCategory": "DeveloperApplication",
    "description": "Cognitive Exchange AI -- typed knowledge system for LLM agents",
    "offers": { "@type": "Offer", "price": "0", "priceCurrency": "USD" }
  }
  </script>
  <style>
    :root {
      --primary: #6366f1;
      --secondary: #0ea5e9;
      --accent: #f59e0b;
      --bg: #0f0f23;
      --text: #f1f5f9;
    }
    @media (prefers-color-scheme: light) {
      :root { --bg: #ffffff; --text: #0f0f23; }
    }
    html { font-family: 'Inter', sans-serif; background: var(--bg); color: var(--text); }
    .mono { font-family: 'JetBrains Mono', monospace; }
  </style>
</head>
<body class="bg-gray-950 text-gray-100 antialiased dark">

  <!-- NAV -->
  <nav aria-label="Main navigation" class="fixed top-0 w-full z-50 bg-gray-950/80 backdrop-blur border-b border-gray-800">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 flex items-center justify-between h-16">
      <span class="font-bold text-xl text-indigo-400 mono">CEXAI</span>
      <div class="hidden md:flex gap-6 text-sm text-gray-400">
        <a href="#features" class="hover:text-white transition">Features</a>
        <a href="#how-it-works" class="hover:text-white transition">How it works</a>
        <a href="#pricing" class="hover:text-white transition">Pricing</a>
        <a href="#faq" class="hover:text-white transition">FAQ</a>
      </div>
      <a href="#pricing" data-track="nav-cta" class="bg-indigo-600 hover:bg-indigo-500 text-white text-sm font-semibold px-4 py-2 rounded-lg transition">
        Get Started
      </a>
      <button aria-label="Open menu" id="menu-toggle" class="md:hidden text-gray-400 hover:text-white">
        <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/>
        </svg>
      </button>
    </div>
    <div id="mobile-menu" class="hidden md:hidden px-4 pb-4 flex flex-col gap-3 text-sm text-gray-400 border-t border-gray-800">
      <a href="#features" class="hover:text-white">Features</a>
      <a href="#how-it-works" class="hover:text-white">How it works</a>
      <a href="#pricing" class="hover:text-white">Pricing</a>
      <a href="#faq" class="hover:text-white">FAQ</a>
    </div>
  </nav>

  <!-- HERO -->
  <section id="hero" aria-label="Hero" class="min-h-screen flex items-center pt-16 bg-gradient-to-br from-gray-950 via-indigo-950 to-gray-950">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 py-20 text-center">
      <span class="inline-block bg-indigo-900/60 text-indigo-300 text-xs font-semibold px-3 py-1 rounded-full mb-6 uppercase tracking-wider">
        300 kinds -- 12 pillars -- 8 nuclei
      </span>
      <h1 class="text-4xl sm:text-6xl md:text-7xl font-extrabold leading-tight mb-6">
        The AI Brain<br>
        <span class="text-indigo-400">That Never Forgets</span>
      </h1>
      <p class="text-lg sm:text-xl text-gray-400 max-w-3xl mx-auto mb-10">
        CEXAI is not an agent. It is a typed knowledge system -- every conversation compiles
        into governed, searchable, composable knowledge assets. Runs on Claude, GPT, Gemini, or Ollama.
      </p>
      <div class="flex flex-col sm:flex-row gap-4 justify-center">
        <a href="#pricing" data-track="hero-primary-cta"
           class="bg-indigo-600 hover:bg-indigo-500 text-white font-bold px-8 py-4 rounded-xl text-lg transition shadow-lg shadow-indigo-900/50">
          Start for Free
        </a>
        <a href="#how-it-works" data-track="hero-secondary-cta"
           class="border border-gray-700 hover:border-indigo-500 text-gray-300 hover:text-white font-semibold px-8 py-4 rounded-xl text-lg transition">
          See How It Works
        </a>
      </div>
      <p class="mt-8 text-sm text-gray-600">Open source -- MIT license -- Your repo, your data</p>
    </div>
  </section>

  <!-- PROBLEM -->
  <section id="problem" aria-label="Problem" class="py-24 bg-gray-900">
    <div class="max-w-7xl mx-auto px-4 sm:px-6">
      <h2 class="text-3xl sm:text-4xl font-bold text-center mb-4">Raw LLMs Forget Everything</h2>
      <p class="text-gray-400 text-center max-w-2xl mx-auto mb-16">Every session starts blank. You re-explain context. Knowledge evaporates. Your AI is smart but amnesiac.</p>
      <div class="grid md:grid-cols-3 gap-8">
        <div class="bg-gray-950 rounded-2xl p-8 border border-gray-800">
          <div class="text-4xl mb-4">?</div>
          <h3 class="text-xl font-semibold mb-2">Context Re-entry Tax</h3>
          <p class="text-gray-400">Every new session costs 20-30 minutes re-explaining who you are, what you've built, and what matters.</p>
        </div>
        <div class="bg-gray-950 rounded-2xl p-8 border border-gray-800">
          <div class="text-4xl mb-4">!</div>
          <h3 class="text-xl font-semibold mb-2">Knowledge Silos</h3>
          <p class="text-gray-400">Insights from one session never reach another. Decisions made in July are forgotten by August.</p>
        </div>
        <div class="bg-gray-950 rounded-2xl p-8 border border-gray-800">
          <div class="text-4xl mb-4">X</div>
          <h3 class="text-xl font-semibold mb-2">No Governance</h3>
          <p class="text-gray-400">No quality gates, no version control, no audit trail. The AI just produces -- no system catches errors.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- SOLUTION -->
  <section id="solution" aria-label="Solution" class="py-24 bg-gray-950">
    <div class="max-w-7xl mx-auto px-4 sm:px-6">
      <div class="grid md:grid-cols-2 gap-12 items-center">
        <div>
          <span class="text-indigo-400 font-semibold text-sm uppercase tracking-wider">The CEXAI Difference</span>
          <h2 class="text-3xl sm:text-4xl font-bold mt-2 mb-6">Self-Assimilating Knowledge Infrastructure</h2>
          <p class="text-gray-400 mb-6">Every conversation compiles into typed, versioned, peer-reviewed artifacts. 300 kinds. Governed by the 8F reasoning pipeline. Searchable. Composable. Sovereign.</p>
          <ul class="space-y-3 text-gray-300">
            <li class="flex items-center gap-3"><span class="text-indigo-400 font-bold">[OK]</span> Knowledge persists across sessions</li>
            <li class="flex items-center gap-3"><span class="text-indigo-400 font-bold">[OK]</span> Every artifact has frontmatter + quality gate</li>
            <li class="flex items-center gap-3"><span class="text-indigo-400 font-bold">[OK]</span> Runs on any LLM -- no vendor lock-in</li>
            <li class="flex items-center gap-3"><span class="text-indigo-400 font-bold">[OK]</span> Lives in your git repo -- your data</li>
          </ul>
        </div>
        <div class="bg-gray-900 rounded-2xl p-6 border border-indigo-900 mono text-sm">
          <div class="text-indigo-400 mb-3 text-xs uppercase tracking-wider">8F Pipeline Trace</div>
          <pre class="text-gray-300 text-xs leading-relaxed overflow-x-auto">F1 CONSTRAIN: kind=knowledge_card, pillar=P01
F2 BECOME: kc-builder loaded (12 ISOs)
F3 INJECT: 7 context sources. Match: 81%
F4 REASON: 5 sections, approach=template
F5 CALL: compile+doctor ready. 4 similar found.
F6 PRODUCE: 2,840 bytes, 5 sections, density=0.88
F7 GOVERN: 9.2/10. Gates: 7/7.
F8 COLLABORATE: saved. Compiled. Committed.</pre>
        </div>
      </div>
    </div>
  </section>

  <!-- FEATURES -->
  <section id="features" aria-label="Features" class="py-24 bg-gray-900">
    <div class="max-w-7xl mx-auto px-4 sm:px-6">
      <h2 class="text-3xl sm:text-4xl font-bold text-center mb-4">Everything a Knowledge System Needs</h2>
      <p class="text-gray-400 text-center max-w-2xl mx-auto mb-16">Composable, sovereign, self-assimilating. The factory floor for typed AI knowledge.</p>
      <div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-6">
        <div class="bg-gray-950 rounded-2xl p-6 border border-gray-800 hover:border-indigo-700 transition">
          <div class="w-10 h-10 bg-indigo-900 rounded-lg flex items-center justify-center mb-4 text-indigo-300 font-bold">8F</div>
          <h3 class="font-semibold text-lg mb-2">8F Reasoning Pipeline</h3>
          <p class="text-gray-400 text-sm">Every artifact passes F1 CONSTRAIN through F8 COLLABORATE. No exceptions. Professional output from 5-word input.</p>
        </div>
        <div class="bg-gray-950 rounded-2xl p-6 border border-gray-800 hover:border-indigo-700 transition">
          <div class="w-10 h-10 bg-sky-900 rounded-lg flex items-center justify-center mb-4 text-sky-300 font-bold">300</div>
          <h3 class="font-semibold text-lg mb-2">300 Kind Taxonomy</h3>
          <p class="text-gray-400 text-sm">From knowledge_card to data_contract to landing_page -- every concept has a canonical typed home with its own builder.</p>
        </div>
        <div class="bg-gray-950 rounded-2xl p-6 border border-gray-800 hover:border-indigo-700 transition">
          <div class="w-10 h-10 bg-amber-900 rounded-lg flex items-center justify-center mb-4 text-amber-300 font-bold">12P</div>
          <h3 class="font-semibold text-lg mb-2">12 Pillar Architecture</h3>
          <p class="text-gray-400 text-sm">Knowledge, Model, Prompt, Tools, Output, Schema, Eval, Architecture, Config, Memory, Feedback, Orchestration.</p>
        </div>
        <div class="bg-gray-950 rounded-2xl p-6 border border-gray-800 hover:border-indigo-700 transition">
          <div class="w-10 h-10 bg-green-900 rounded-lg flex items-center justify-center mb-4 text-green-300 font-bold">N7</div>
          <h3 class="font-semibold text-lg mb-2">7 Specialist Nuclei</h3>
          <p class="text-gray-400 text-sm">N01 Intelligence through N07 Orchestrator. Each a specialist agent with sin-lens bias and 1M context window.</p>
        </div>
        <div class="bg-gray-950 rounded-2xl p-6 border border-gray-800 hover:border-indigo-700 transition">
          <div class="w-10 h-10 bg-rose-900 rounded-lg flex items-center justify-center mb-4 text-rose-300 font-bold">~</div>
          <h3 class="font-semibold text-lg mb-2">Multi-Runtime Sovereign</h3>
          <p class="text-gray-400 text-sm">Claude, GPT, Gemini, or Ollama. Knowledge lives in your git repo, not a vendor's cloud. No API key, no problem.</p>
        </div>
        <div class="bg-gray-950 rounded-2xl p-6 border border-gray-800 hover:border-indigo-700 transition">
          <div class="w-10 h-10 bg-purple-900 rounded-lg flex items-center justify-center mb-4 text-purple-300 font-bold">Q</div>
          <h3 class="font-semibold text-lg mb-2">Quality Gates</h3>
          <p class="text-gray-400 text-sm">H01-H06 universal gates + kind-specific gates. 8.0 floor. 9.0 target. Peer review only -- no self-scoring.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- HOW IT WORKS -->
  <section id="how-it-works" aria-label="How it works" class="py-24 bg-gray-950">
    <div class="max-w-5xl mx-auto px-4 sm:px-6 text-center">
      <h2 class="text-3xl sm:text-4xl font-bold mb-4">From 5 Words to Production Artifact</h2>
      <p class="text-gray-400 max-w-2xl mx-auto mb-16">The 8F pipeline is the force multiplier. You describe intent. CEXAI delivers professional output.</p>
      <div class="grid md:grid-cols-3 gap-8 text-left">
        <div class="relative">
          <div class="w-12 h-12 bg-indigo-600 rounded-full flex items-center justify-center text-white font-bold text-xl mb-4">1</div>
          <h3 class="font-semibold text-lg mb-2">Describe Intent</h3>
          <p class="text-gray-400 text-sm">"Create a landing page for my SaaS product" -- that is the full user input. 7 words.</p>
        </div>
        <div class="relative">
          <div class="w-12 h-12 bg-sky-600 rounded-full flex items-center justify-center text-white font-bold text-xl mb-4">2</div>
          <h3 class="font-semibold text-lg mb-2">8F Executes</h3>
          <p class="text-gray-400 text-sm">F1 resolves kind=landing_page. F2 loads builder. F3 injects 10 context sources. F4 plans 12 sections. F6 produces.</p>
        </div>
        <div class="relative">
          <div class="w-12 h-12 bg-green-600 rounded-full flex items-center justify-center text-white font-bold text-xl mb-4">3</div>
          <h3 class="font-semibold text-lg mb-2">Governed Artifact</h3>
          <p class="text-gray-400 text-sm">F7 validates quality gates. F8 saves, compiles, commits to git, and signals completion. Done.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- PRICING -->
  <section id="pricing" aria-label="Pricing" class="py-24 bg-gray-900">
    <div class="max-w-5xl mx-auto px-4 sm:px-6 text-center">
      <h2 class="text-3xl sm:text-4xl font-bold mb-4">Simple, Open Pricing</h2>
      <p class="text-gray-400 max-w-xl mx-auto mb-16">CEXAI is MIT-licensed and free to self-host. Premium support and infoproducts available.</p>
      <div class="grid md:grid-cols-3 gap-6">
        <div class="bg-gray-950 rounded-2xl p-8 border border-gray-800">
          <h3 class="font-bold text-lg mb-2">Open Source</h3>
          <div class="text-4xl font-extrabold my-4">$0</div>
          <p class="text-gray-400 text-sm mb-6">Full repo, all 300 kinds, all builders, self-hosted on any LLM.</p>
          <ul class="text-left space-y-2 text-sm text-gray-300 mb-8">
            <li>[OK] Full 8F pipeline</li>
            <li>[OK] 300 kind taxonomy</li>
            <li>[OK] Claude + Gemini + Ollama</li>
            <li>[OK] MIT license</li>
          </ul>
          <a href="https://github.com/cexai/cex" data-track="pricing-free-cta"
             class="block w-full border border-gray-700 hover:border-indigo-500 text-gray-300 hover:text-white font-semibold py-3 rounded-xl transition text-center">
            Clone on GitHub
          </a>
        </div>
        <div class="bg-indigo-950 rounded-2xl p-8 border-2 border-indigo-500 relative">
          <span class="absolute -top-3 left-1/2 -translate-x-1/2 bg-indigo-500 text-white text-xs font-bold px-3 py-1 rounded-full">RECOMMENDED</span>
          <h3 class="font-bold text-lg mb-2">Pro Course</h3>
          <div class="text-4xl font-extrabold my-4">$197</div>
          <p class="text-gray-400 text-sm mb-6">Learn to build with CEXAI. Video course covering 8F, 12P, 300 kinds methodology.</p>
          <ul class="text-left space-y-2 text-sm text-gray-300 mb-8">
            <li>[OK] 40+ video lessons</li>
            <li>[OK] Live grid orchestration</li>
            <li>[OK] Private community</li>
            <li>[OK] Lifetime updates</li>
          </ul>
          <a href="#" data-track="pricing-pro-cta"
             class="block w-full bg-indigo-600 hover:bg-indigo-500 text-white font-bold py-3 rounded-xl transition text-center">
            Enroll Now
          </a>
        </div>
        <div class="bg-gray-950 rounded-2xl p-8 border border-gray-800">
          <h3 class="font-bold text-lg mb-2">Enterprise</h3>
          <div class="text-4xl font-extrabold my-4">Custom</div>
          <p class="text-gray-400 text-sm mb-6">Dedicated onboarding, custom nucleus development, priority support.</p>
          <ul class="text-left space-y-2 text-sm text-gray-300 mb-8">
            <li>[OK] Custom nucleus builds</li>
            <li>[OK] Private deployment</li>
            <li>[OK] SLA guarantee</li>
            <li>[OK] Dedicated support</li>
          </ul>
          <a href="mailto:hello@cexai.dev" data-track="pricing-enterprise-cta"
             class="block w-full border border-gray-700 hover:border-indigo-500 text-gray-300 hover:text-white font-semibold py-3 rounded-xl transition text-center">
            Contact Us
          </a>
        </div>
      </div>
    </div>
  </section>

  <!-- FAQ -->
  <section id="faq" aria-label="Frequently asked questions" class="py-24 bg-gray-950">
    <div class="max-w-3xl mx-auto px-4 sm:px-6">
      <h2 class="text-3xl sm:text-4xl font-bold text-center mb-16">Frequently Asked Questions</h2>
      <div class="space-y-4" id="faq-list">
        <details class="bg-gray-900 rounded-xl p-6 border border-gray-800 group" open>
          <summary class="font-semibold cursor-pointer flex items-center justify-between">
            What makes CEXAI different from using Claude or GPT directly?
            <span class="text-indigo-400 group-open:rotate-45 transition-transform text-xl">+</span>
          </summary>
          <p class="text-gray-400 mt-4 text-sm">CEXAI adds the 8F reasoning pipeline, 300-kind typed taxonomy, quality gates, and git-backed persistence on top of any LLM. Raw LLMs forget everything. CEXAI compiles every output into governed, searchable knowledge assets.</p>
        </details>
        <details class="bg-gray-900 rounded-xl p-6 border border-gray-800 group">
          <summary class="font-semibold cursor-pointer flex items-center justify-between">
            Which LLMs are supported?
            <span class="text-indigo-400 group-open:rotate-45 transition-transform text-xl">+</span>
          </summary>
          <p class="text-gray-400 mt-4 text-sm">Claude (Opus, Sonnet, Haiku), GPT-4o, Gemini 2.5, and any Ollama model. Routing is configured per-nucleus via YAML -- no code changes required to switch providers.</p>
        </details>
        <details class="bg-gray-900 rounded-xl p-6 border border-gray-800 group">
          <summary class="font-semibold cursor-pointer flex items-center justify-between">
            Do I need programming experience to use CEXAI?
            <span class="text-indigo-400 group-open:rotate-45 transition-transform text-xl">+</span>
          </summary>
          <p class="text-gray-400 mt-4 text-sm">No. CEXAI was built by a non-traditional developer using prompt engineering. The methodology (8F, 12P, 300 kinds) is teachable to anyone. The Pro Course covers the full methodology from zero.</p>
        </details>
        <details class="bg-gray-900 rounded-xl p-6 border border-gray-800 group">
          <summary class="font-semibold cursor-pointer flex items-center justify-between">
            Where does my data live?
            <span class="text-indigo-400 group-open:rotate-45 transition-transform text-xl">+</span>
          </summary>
          <p class="text-gray-400 mt-4 text-sm">In your git repository. CEXAI is self-hosted -- no data leaves your infrastructure. The knowledge graph lives in Markdown files that you own, version, and can move anywhere.</p>
        </details>
        <details class="bg-gray-900 rounded-xl p-6 border border-gray-800 group">
          <summary class="font-semibold cursor-pointer flex items-center justify-between">
            What is the 8F pipeline?
            <span class="text-indigo-400 group-open:rotate-45 transition-transform text-xl">+</span>
          </summary>
          <p class="text-gray-400 mt-4 text-sm">8F stands for 8 Functions: CONSTRAIN, BECOME, INJECT, REASON, CALL, PRODUCE, GOVERN, COLLABORATE. Every artifact passes all 8 stages. This is what turns a 5-word user input into a professional, governed output.</p>
        </details>
      </div>
    </div>
  </section>

  <!-- FOOTER -->
  <footer role="contentinfo" class="py-12 bg-gray-900 border-t border-gray-800">
    <div class="max-w-7xl mx-auto px-4 sm:px-6">
      <div class="grid md:grid-cols-4 gap-8 mb-8">
        <div>
          <span class="font-bold text-xl text-indigo-400 mono">CEXAI</span>
          <p class="text-gray-500 text-sm mt-2">Cognitive Exchange AI -- typed knowledge system for LLM agents.</p>
        </div>
        <div>
          <h4 class="font-semibold text-sm text-gray-300 mb-3">Product</h4>
          <ul class="space-y-2 text-sm text-gray-500">
            <li><a href="#features" class="hover:text-white transition">Features</a></li>
            <li><a href="#pricing" class="hover:text-white transition">Pricing</a></li>
            <li><a href="#how-it-works" class="hover:text-white transition">How it works</a></li>
          </ul>
        </div>
        <div>
          <h4 class="font-semibold text-sm text-gray-300 mb-3">Resources</h4>
          <ul class="space-y-2 text-sm text-gray-500">
            <li><a href="https://github.com/cexai/cex" class="hover:text-white transition">GitHub</a></li>
            <li><a href="#" class="hover:text-white transition">Documentation</a></li>
            <li><a href="#" class="hover:text-white transition">Examples</a></li>
          </ul>
        </div>
        <div>
          <h4 class="font-semibold text-sm text-gray-300 mb-3">Legal</h4>
          <ul class="space-y-2 text-sm text-gray-500">
            <li><a href="#" class="hover:text-white transition">MIT License</a></li>
            <li><a href="#" class="hover:text-white transition">Privacy</a></li>
          </ul>
        </div>
      </div>
      <div class="border-t border-gray-800 pt-6 flex flex-col sm:flex-row items-center justify-between gap-4 text-sm text-gray-600">
        <span>2026 CEXAI -- MIT License</span>
        <span class="mono text-xs">300 kinds . 12 pillars . 8 nuclei</span>
      </div>
    </div>
  </footer>

  <script>
    // Mobile menu toggle
    const toggle = document.getElementById('menu-toggle');
    const mobileMenu = document.getElementById('mobile-menu');
    if (toggle && mobileMenu) {
      toggle.addEventListener('click', () => mobileMenu.classList.toggle('hidden'));
    }
    // Close mobile menu on link click
    mobileMenu && mobileMenu.querySelectorAll('a').forEach(a => {
      a.addEventListener('click', () => mobileMenu.classList.add('hidden'));
    });
  </script>
</body>
</html>
```

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_schema_landing_page]] | upstream | 0.55 |
| [[landing-page-builder]] | upstream | 0.50 |
| [[bld_prompt_landing_page]] | upstream | 0.48 |
| [[kc_landing_page]] | upstream | 0.45 |
| [[bld_eval_landing_page]] | upstream | 0.42 |


 succeeded in 2263ms:
.\cex_sdk\agent\f8_pipeline.py:23:    "landing_page": "P05",
.\archetypes\builders\analyst-briefing-builder\bld_orchestration_analyst_briefing.md:17:keywords: [analyst_briefing construction, collaboration analyst briefing, analyst_briefing, builder, collaboration, landing_page-builder, case_study-builder, crew role
.\archetypes\builders\analyst-briefing-builder\bld_orchestration_analyst_briefing.md:47:Does NOT produce sales pitch decks (handled by `landing_page-builder`), press releases (handled by marketing), or customer case studies (handled by `case_study-builder`). Legal review of embargo content is managed by the Legal Team, not this builder. Does NOT claim specific Magic Quadrant positions -- positions are analyst-determined; builder can only claim "target" or "submitted" positions.
.\cex_sdk\agent\cex_agent.py:44:        return "landing_page"
.\archetypes\builders\_shared\bld_architecture_default.md:36:| P05 Output | production artifacts | N03 | landing_page, formatter, parser |
.\README.md:138:| P05 | Output | landing_page, formatter, parser, diagram |
.\_courses\pillar_briefs\brief_p05_output_en.md:75:| `landing_page` | Production | Complete HTML page (12 sections, responsive, SEO) | No |
.\_courses\pillar_briefs\brief_p05_output_en.md:226:  landing_page | pitch_deck | case_study | quickstart_guide | ...
.\_courses\pillar_briefs\brief_p05_output_en.md:235:The production artifact kinds (`landing_page`, `pitch_deck`, etc.) are the terminal node of the output pipeline. They are the complete deliverables: structured, validated, ready for a human or system to consume without further processing.
.\_courses\pillar_briefs\brief_p05_output_en.md:266:**Landing page as a complete typed artifact** (`N00_genesis/P05_output/kind_landing_page/kind_manifest_n00.md`):
.\_courses\pillar_briefs\brief_p05_output_en.md:267:The `landing_page` kind defines a complete production artifact with 12 ordered sections, primary CTA, tech stack specification, SEO metadata, and brand variables — all typed fields that drive consistent output regardless of which LLM generates the content.
.\_courses\pillar_briefs\brief_p05_output_en.md:295:**Fix**: treat production content artifacts (`landing_page`, `pitch_deck`, `press_release`) as typed, versioned files with structured fields — separate from application code, deployable independently.
.\_courses\pillar_briefs\brief_p03_prompt_en.md:359:Compiler: kind=landing_page, pillar=P05, nucleus=N03, verb=create
.\_courses\pillar_briefs\brief_p06_schema_pt.md:297:Passar strings como `"n03"`, `"landing_page"`, `"P05"` sem validação. Um único erro de digitação — `"landing-page"` vs. `"landing_page"` — causa uma falha na camada de dispatch que é dolorosa de rastrear.
.\N07_admin\P12_orchestration\auto\wf_auto_research.md:49:| Kind KC missing | No `kc_landing_page.md` | N01 creates it from web research |
.\N07_admin\P01_knowledge\p01_fse_n07_dispatch.md:59:kind: landing_page
.\N07_admin\P01_knowledge\p01_fse_n07_dispatch.md:69:Produce kind=landing_page, pillar=P05, using landing-page-builder ISOs.
.\N07_admin\P01_knowledge\p01_fse_n07_dispatch.md:70:Builder: archetypes/builders/landing-page-builder/
.\N07_admin\P01_knowledge\p01_fse_n07_dispatch.md:71:Output: N03_engineering/P05_output/landing_page_{{slug}}.md
.\_courses\pillar_briefs\brief_p06_schema_en.md:297:Passing around strings like `"n03"`, `"landing_page"`, `"P05"` without validation. A single typo — `"landing-page"` vs. `"landing_page"` — causes a failure at the dispatch layer that is painful to trace.
.\_courses\pillar_briefs\brief_p05_output_pt.md:75:| `landing_page` | Produção | Página HTML completa (12 seções, responsiva, SEO) | Não |
.\_courses\pillar_briefs\brief_p05_output_pt.md:226:  landing_page | pitch_deck | case_study | quickstart_guide | ...
.\_courses\pillar_briefs\brief_p05_output_pt.md:235:Os kinds de artefatos de produção (`landing_page`, `pitch_deck`, etc.) são o nó terminal do pipeline de output. São as entregas completas: estruturadas, validadas, prontas para um humano ou sistema consumir sem processamento adicional.
.\_courses\pillar_briefs\brief_p05_output_pt.md:266:**Landing page como artefato tipado completo** (`N00_genesis/P05_output/kind_landing_page/kind_manifest_n00.md`):
.\_courses\pillar_briefs\brief_p05_output_pt.md:267:O kind `landing_page` define um artefato de produção completo com 12 seções ordenadas, CTA primário, especificação de tech stack, metadados de SEO e variáveis de marca — todos campos tipados que produzem output consistente independentemente de qual LLM gera o conteúdo.
.\_courses\pillar_briefs\brief_p05_output_pt.md:295:**Solução**: trate artefatos de conteúdo de produção (`landing_page`, `pitch_deck`, `press_release`) como arquivos tipados e versionados com campos estruturados — separados do código da aplicação, com deploy independente.
.\_courses\pillar_briefs\brief_p05_output_pt.md:338:| [[n00_landing_page_manifest]] | relacionado | 0.44 |
.\_tools\cex_doctor.py:389:    "landing_page",
.\N07_admin\agent_card_n07.md:60:| P05 | Output | landing_page, output_template, diagram |
.\_tools\cex_8f_motor.py:458:    "landing": [("landing_page", "P05", "PRODUCE")],
.\_tools\cex_8f_motor.py:459:    "landing_page": [("landing_page", "P05", "PRODUCE")],
.\_tools\cex_8f_motor.py:499:    "page": [("landing_page", "P05", "PRODUCE")],
.\N06_commercial\reports\commercial_readiness_20260414b.md:87:| landing_page | Conversion-optimized pages | Go-to-market execution |
.\_tools\tests\test_wave_validator.py:67:        known = ["agent", "knowledge_card", "quality_gate", "landing_page"]
.\N06_commercial\P12_orchestration\workflow_revenue_loop.md:49:    artifact: landing_page (P05)
.\N07_admin\P10_memory\industry_terminology_audit.md:118:| landing_page | — | — | ⚠️ Not an LLM concept. Web dev artifact. |
.\_tools\cex_intent_resolver.py:225:    "landing page": ("landing_page", "P05", "N03"),
.\_tools\cex_intent_resolver.py:226:    "pagina web": ("landing_page", "P05", "N03"),
.\_tools\cex_intent_resolver.py:646:            ("landing page para meu produto", "landing_page", 0.6),
.\archetypes\builders\code-of-conduct-builder\bld_orchestration_code_of_conduct.md:42:| landing_page-builder            | Community health badge signal  | Markdown |
.\N01_intelligence\P10_memory\knowledge_graph_cex_taxonomy.md:113:integration_guide, interactive_demo, landing_page, onboarding_flow,
.\N01_intelligence\P10_memory\knowledge_graph_cex_taxonomy.md:187:| N02 | P03 (copy), P05 (campaigns) | tagline, prompt_template, action_prompt, landing_page, press_release, pitch_deck, case_study, course_module |
.\N01_intelligence\P10_memory\knowledge_graph_cex_taxonomy.md:206:| PRODUCE | F6 | 35 | analyst_briefing, landing_page, pitch_deck, press_release, tagline |
.\N01_intelligence\P01_knowledge\ontology_cex_vocabulary.md:60:| OutputKind | cex:OutputKind | PRODUCE (F6) | 35 | landing_page, pitch_deck, press_release |
.\N07_admin\P10_memory\deep_architecture_audit.md:58:| PRODUCE | 3 | 3% | ⚠️ Low — workflow, dag, chain. Maybe landing_page should be PRODUCE too? |
.\_tools\tests\test_router_kind_routing.py:186:            f.write("---\nkind: landing_page\n---\n# Task\n")
.\_tools\tests\test_router_kind_routing.py:189:        assert kind == "landing_page"
.\_instances\_template\N06_commercial\pricing_model.md:34:    entrega: "[email|landing_page|hotmart_club|ds24_member]"
.\_instances\_template\N06_commercial\pricing_model.md:165:    landing_page_conversion_pct: "[PERCENTUAL — e.g. 0.03]"
.\_docs\FAQ.md:121:You type "make me a landing page." CEX responds with "Dispatching landing-page-builder
.\_docs\FAQ.md:126:by mapping your words to its taxonomy: a specific kind (`landing_page`), a specific
.\_docs\FAQ.md:181:- **Kind**: `landing_page` (from 123 possible types)
.\_docs\FAQ.md:184:- **Builder**: landing-page-builder with 13 ISO components
.\_docs\FAQ.md:190:3. **Synonym expansion**: 65+ synonym pairs (e.g., "webpage" -> "landing_page")
.\N07_admin\P07_evals\audit_self_review_n07.md:76:| N02 Marketing | N07 -> N02 | Copy, campaigns, brand voice, taglines | prompt_template, landing_page, tagline | signal + artifact path |
.\N07_admin\P07_evals\audit_self_review_n07.md:81:| N01 -> N02 | Cross-nucleus | Research output feeds copy creation | knowledge_card -> landing_page | via grid wave sequencing |
.\archetypes\builders\webinar-script-builder\bld_orchestration_webinar_script.md:85:| Pre-webinar registration page | landing-page-builder | Separate artifact kind and conversion mechanics |
.\_tools\cex_fractal_fill.py:82:        "landing_page", "tagline", "press_release", "prompt_template",
.\_tools\cex_fractal_fill.py:150:        "tagline", "press_release", "landing_page", "pitch_deck",
.\_tools\cex_fractal_fill.py:167:        "tagline", "press_release", "landing_page",
.\_docs\ARCHITECTURE.md:68:| P05 | Output | 5 | formatter, landing_page, output_validator, parser, response_format |
.\_tools\cex_outreach.py:327:        "Quick demo: /build landing_page -> complete, quality-gated artifact"
.\_docs\tests\e2e_results.json:19:          "kind": "landing_page",
.\N01_intelligence\P01_knowledge\kc_kind_dependency_graph.md:152:| landing_page | knowledge_card, prompt_template | tagline | none |
.\N01_intelligence\P01_knowledge\kc_kind_dependency_graph.md:153:| pricing_page | content_monetization, knowledge_card | landing_page | none |
.\N01_intelligence\P01_knowledge\kc_kind_dependency_graph.md:163:| interactive_demo | prompt_template, knowledge_card | landing_page | none |
.\N01_intelligence\P01_knowledge\kc_kind_dependency_graph.md:164:| product_tour | landing_page, knowledge_card | prompt_template | none |
.\N01_intelligence\P01_knowledge\kc_kind_dependency_graph.md:394:| ecommerce_vertical | knowledge_card, content_monetization | landing_page | none |
.\_docs\tests\e2e_output\petshop_landing.md:3:kind: landing_page
.\_data\ft\MODEL_CARD.md:111:| Intent classification | "build me a landing page for my SaaS product" | `landing_page / P05 / N03 / build` (correct) |
.\archetypes\builders\capability-registry-builder\bld_output_capability_registry.md:76:| "who can build a landing page?" | landing-page-builder | {{score}} | domain=landing_page, pillar=P05 |
.\archetypes\builders\capability-registry-builder\bld_eval_capability_registry.md:114:The landing-page-builder has `quality: null` (unscored). Inventing a score of 8.5 misleads N07 into preferring this builder over genuinely scored alternatives. Use "unscored" when source has null.
.\_tools\cex_router_v2.py:291:    if "kind: tagline" in text or "kind: landing_page" in text or "brand" in text:
.\_docs\tests\e2e_config.yaml:21:      - landing_page
.\_docs\ONBOARDING.md:219:CEX resolves:      kind = landing_page
.\_docs\ONBOARDING.md:221:                   builder = landing-page-builder (13 components)
.\N06_commercial\P08_architecture\pattern_funnel_architecture.md:141:    landing_page_views: 0
.\N06_commercial\P08_architecture\integration_content_factory.md:412:    - landing_page
.\N06_commercial\P08_architecture\component_map_n06.md:50:| P05 Output | 34 | landing_page, pricing_page, pitch_deck, case_study |
.\N06_commercial\P08_architecture\component_map_n06.md:106:  +-- Acquisition: landing_page + press_release
.\_docs\HOME.md:51:| P05 | Output | landing_page, formatter, diagram |
.\N01_intelligence\P01_knowledge\kc_cex_positioning_analysis.md:366:to build infrastructure. You say "landing page" -- CEX knows it is kind `landing_page`, pillar
.\N01_intelligence\P01_knowledge\kc_cex_positioning_analysis.md:386:CEX sabe que e tipo `landing_page`, pilar P05, carrega os 12 ISOs do builder de landing
.\N01_intelligence\P01_knowledge\kc_cex_positioning_analysis.md:419:| No visual demo (GIF/video) | HIGH | 30-second GIF showing `/build landing_page` producing a full artifact |
.\N01_intelligence\P01_knowledge\kc_cex_positioning_analysis.md:442:| First command | `/build landing_page` | Builder ISOs, F1-F8 trace, quality gates |
.\_docs\FEEDBACK_REPORT.md:244:| archetypes/builders/landing-page-builder/bld_system_prompt_l | 9.2 | 0.86 | 2d | system_prompt |
.\_docs\FEEDBACK_REPORT.md:1465:| archetypes/builders/landing-page-builder/bld_architecture_la | 9.1 | 0.86 | 2d | architecture |
.\_docs\FEEDBACK_REPORT.md:1466:| archetypes/builders/landing-page-builder/bld_config_landing_ | 9.1 | 0.84 | 2d | config |
.\_docs\FEEDBACK_REPORT.md:1467:| archetypes/builders/landing-page-builder/bld_examples_landin | 9.1 | 0.86 | 2d | examples |
.\_docs\FEEDBACK_REPORT.md:1468:| archetypes/builders/landing-page-builder/bld_manifest_landin | 9.1 | 0.84 | 0d | type_builder |
.\_docs\FEEDBACK_REPORT.md:1469:| archetypes/builders/landing-page-builder/bld_quality_gate_la | 9.1 | 0.86 | 2d | quality_gate |
.\_docs\FEEDBACK_REPORT.md:1470:| archetypes/builders/landing-page-builder/bld_schema_landing_ | 9.1 | 0.86 | 2d | schema |
.\_docs\FEEDBACK_REPORT.md:1471:| archetypes/builders/landing-page-builder/bld_tools_landing_p | 9.1 | 0.80 | 2d | tools |
.\_docs\FEEDBACK_REPORT.md:2342:| P01_knowledge/library/kind/kc_landing_page.md | 9.0 | 0.80 | 4d | knowledge_card |
.\_docs\FEEDBACK_REPORT.md:3033:| archetypes/builders/landing-page-builder/bld_collaboration_l | 9.0 | 0.83 | 2d | collaboration |
.\_docs\FEEDBACK_REPORT.md:3034:| archetypes/builders/landing-page-builder/bld_instruction_lan | 9.0 | 0.95 | 2d | instruction |
.\_docs\FEEDBACK_REPORT.md:3035:| archetypes/builders/landing-page-builder/bld_knowledge_card_ | 9.0 | 0.89 | 2d | knowledge_card |
.\_docs\FEEDBACK_REPORT.md:3036:| archetypes/builders/landing-page-builder/bld_memory_landing_ | 9.0 | 0.76 | 0d | memory |
.\_docs\FEEDBACK_REPORT.md:3037:| archetypes/builders/landing-page-builder/bld_output_template | 9.0 | 0.83 | 2d | output_template |
.\_docs\FEEDBACK_REPORT.md:3616:| N02_marketing/artifacts/landing_page_template.md | 9.0 | 0.75 | 3d | prompt_template |
.\_docs\FEEDBACK_REPORT.md:3630:| N02_marketing/P05_output/landing_page_template.md | 9.0 | 0.87 | 4d | output_validator |
.\_docs\FEEDBACK_REPORT.md:4082:| N02_marketing/artifacts/landing_page_template.md | 9.0 | 0.75 | 3d | prompt_template |
.\_docs\FEEDBACK_REPORT.md:4197:| archetypes/builders/landing-page-builder/bld_memory_landing_ | 9.0 | 0.76 | 0d | memory |
.\N01_intelligence\P01_knowledge\kc_benchmark_tool_vs_llm.md:213:| 4 | "write landing page for pet store" | `tpl_landing_page.md` | 90% | 0.88 | YES |
.\_tools\cex_kind_classifier.py:8:  python _tools/cex_kind_classifier.py --kind landing_page  # single kind detail
.\_docs\specs\spec_8f_tag_enrichment.md:114:function_def, interactive_demo, landing_page, multimodal_prompt,
.\_tools\tests\test_intent_resolver.py:91:    def test_landing_page(self):
.\_tools\tests\test_intent_resolver.py:94:        assert result[0] == "landing_page"
.\_docs\specs\spec_cex_architecture_review.md:252:| P05 | Output | `N00_genesis/P05_output/_schema.yaml` | landing_page, formatter, parser |
.\_tools\cex_wave_validator.py:145:    "landing_page":        ["landing", "hero", "CTA", "conversion"],
.\_tools\tests\test_gen_fractal_handoffs.py:86:        result = render_handoff("W4", "n02", ["landing_page"])
.\_docs\specs\spec_context_assembly.md:80:  F1 CONSTRAIN: kind=landing_page, pillar=P05
.\_docs\specs\spec_context_assembly.md:83:    archetypes/builders/landing-page-builder/   (13 components)
.\_docs\specs\spec_context_assembly.md:84:    P01_knowledge/library/kind/kc_landing_page.md
.\_docs\specs\spec_context_assembly.md:85:    P05_output/templates/tpl_landing_page.md
.\_docs\specs\spec_context_assembly.md:86:    P06_schema/contracts/landing_page_schema.yaml
.\_docs\security\kind_tool_dependency_matrix.md:204:| landing_page | P05 | YES | no | Complete production-ready landing page with 12 sections, res |
.\_docs\release_notes_v1.md:55:Natural language in any language maps to `{kind, pillar, nucleus, verb}` tuples. 293/300 kinds covered (100%). Say "make me a landing page" or "criar landing page" and the system resolves: `kind=landing_page, pillar=P05, nucleus=N03, verb=create`.
.\_docs\specs\spec_iso_defense_for_llms.md:142:| Find eval criteria for landing_page | Search 47 files | `bld_eval_landing_page.md` -- deterministic |
.\archetypes\builders\contributor-guide-builder\bld_architecture_contributor_guide.md:97:  +-- landing_page builder
.\archetypes\builders\landing-page-builder\bld_tools_landing_page.md:2:id: bld_tools_landing_page
.\archetypes\builders\landing-page-builder\bld_tools_landing_page.md:5:builder: landing-page-builder
.\archetypes\builders\landing-page-builder\bld_tools_landing_page.md:10:tags: [landing_page, builder, examples]
.\archetypes\builders\landing-page-builder\bld_tools_landing_page.md:16:keywords: [landing page construction, tools landing page, landing_page, builder, examples, brand_config_reader, cex_query.py, cex_retriever.py, browser_playwright, browser_design_extractor]
.\archetypes\builders\landing-page-builder\bld_tools_landing_page.md:20:  - bld_collaboration_landing_page
.\archetypes\builders\landing-page-builder\bld_tools_landing_page.md:21:  - bld_memory_landing_page
.\archetypes\builders\landing-page-builder\bld_tools_landing_page.md:22:  - bld_output_template_landing_page
.\archetypes\builders\landing-page-builder\bld_tools_landing_page.md:23:  - bld_schema_landing_page
.\archetypes\builders\landing-page-builder\bld_tools_landing_page.md:24:  - bld_architecture_landing_page
.\archetypes\builders\landing-page-builder\bld_tools_landing_page.md:55:id: bld_tools_landing_page
.\archetypes\builders\landing-page-builder\bld_tools_landing_page.md:81:| [[bld_collaboration_landing_page]] | downstream | 0.46 |
.\archetypes\builders\landing-page-builder\bld_tools_landing_page.md:82:| [[bld_memory_landing_page]] | downstream | 0.42 |
.\archetypes\builders\landing-page-builder\bld_tools_landing_page.md:83:| [[bld_output_template_landing_page]] | downstream | 0.41 |
.\archetypes\builders\landing-page-builder\bld_tools_landing_page.md:84:| [[bld_schema_landing_page]] | downstream | 0.36 |
.\archetypes\builders\landing-page-builder\bld_tools_landing_page.md:85:| [[bld_architecture_landing_page]] | downstream | 0.36 |
.\archetypes\builders\landing-page-builder\bld_schema_landing_page.md:2:id: bld_schema_landing_page
.\archetypes\builders\landing-page-builder\bld_schema_landing_page.md:5:builder: landing-page-builder
.\archetypes\builders\landing-page-builder\bld_schema_landing_page.md:10:tags: [landing_page, builder, examples]
.\archetypes\builders\landing-page-builder\bld_schema_landing_page.md:16:keywords: [landing page construction, schema landing page, landing_page, builder, examples, landing page output, open graph, pipeline integration, related artifacts, landing page]
.\archetypes\builders\landing-page-builder\bld_schema_landing_page.md:20:  - n00_landing_page_manifest
.\archetypes\builders\landing-page-builder\bld_schema_landing_page.md:23:  - bld_config_landing_page
.\archetypes\builders\landing-page-builder\bld_schema_landing_page.md:31:kind: landing_page
.\archetypes\builders\landing-page-builder\bld_schema_landing_page.md:94:| [[n00_landing_page_manifest]] | upstream | 0.44 |
.\archetypes\builders\landing-page-builder\bld_schema_landing_page.md:97:| [[bld_config_landing_page]] | related | 0.40 |
.\archetypes\builders\landing-page-builder\bld_prompt_landing_page.md:2:id: bld_instruction_landing_page
.\archetypes\builders\landing-page-builder\bld_prompt_landing_page.md:5:builder: landing-page-builder
.\archetypes\builders\landing-page-builder\bld_prompt_landing_page.md:10:tags: [landing_page, builder, examples]
.\archetypes\builders\landing-page-builder\bld_prompt_landing_page.md:16:keywords: [landing page construction, instruction landing page, landing_page, builder, examples, landing page construction pipeline, use tailwind, open graph, stack options, app router]
.\archetypes\builders\landing-page-builder\bld_prompt_landing_page.md:20:  - landing-page-builder
.\archetypes\builders\landing-page-builder\bld_prompt_landing_page.md:21:  - kc_landing_page
.\archetypes\builders\landing-page-builder\bld_prompt_landing_page.md:22:  - bld_architecture_landing_page
.\archetypes\builders\landing-page-builder\bld_prompt_landing_page.md:23:  - bld_quality_gate_landing_page
.\archetypes\builders\landing-page-builder\bld_prompt_landing_page.md:24:  - bld_schema_landing_page
.\archetypes\builders\landing-page-builder\bld_prompt_landing_page.md:72:| [[landing-page-builder]] | downstream | 0.49 |
.\archetypes\builders\landing-page-builder\bld_prompt_landing_page.md:73:| [[kc_landing_page]] | upstream | 0.45 |
.\archetypes\builders\landing-page-builder\bld_prompt_landing_page.md:74:| [[bld_architecture_landing_page]] | downstream | 0.42 |
.\archetypes\builders\landing-page-builder\bld_prompt_landing_page.md:75:| [[bld_quality_gate_landing_page]] | downstream | 0.39 |
.\archetypes\builders\landing-page-builder\bld_prompt_landing_page.md:76:| [[bld_schema_landing_page]] | downstream | 0.36 |
.\archetypes\builders\landing-page-builder\bld_output_landing_page.md:2:id: bld_output_template_landing_page
.\archetypes\builders\landing-page-builder\bld_output_landing_page.md:5:builder: landing-page-builder
.\archetypes\builders\landing-page-builder\bld_output_landing_page.md:10:tags: [landing_page, builder, examples]
.\archetypes\builders\landing-page-builder\bld_output_landing_page.md:16:keywords: [landing page construction, output template landing page, landing_page, builder, examples, ## deploy instructions
.\archetypes\builders\landing-page-builder\bld_output_landing_page.md:21:  - bld_tools_landing_page
.\archetypes\builders\landing-page-builder\bld_output_landing_page.md:22:  - bld_schema_landing_page
.\archetypes\builders\landing-page-builder\bld_output_landing_page.md:23:  - bld_memory_landing_page
.\archetypes\builders\landing-page-builder\bld_output_landing_page.md:24:  - bld_collaboration_landing_page
.\archetypes\builders\landing-page-builder\bld_output_landing_page.md:25:  - bld_architecture_landing_page
.\archetypes\builders\landing-page-builder\bld_output_landing_page.md:31:id: landing_page_{{BRAND_SLUG}}
.\archetypes\builders\landing-page-builder\bld_output_landing_page.md:32:kind: landing_page
.\archetypes\builders\landing-page-builder\bld_output_landing_page.md:37:author: landing-page-builder
.\archetypes\builders\landing-page-builder\bld_output_landing_page.md:95:| [[bld_tools_landing_page]] | upstream | 0.51 |
.\archetypes\builders\landing-page-builder\bld_output_landing_page.md:96:| [[bld_schema_landing_page]] | downstream | 0.50 |
.\archetypes\builders\landing-page-builder\bld_output_landing_page.md:97:| [[bld_memory_landing_page]] | downstream | 0.49 |
.\archetypes\builders\landing-page-builder\bld_output_landing_page.md:98:| [[bld_collaboration_landing_page]] | downstream | 0.48 |
.\archetypes\builders\landing-page-builder\bld_output_landing_page.md:99:| [[bld_architecture_landing_page]] | downstream | 0.45 |
.\archetypes\builders\landing-page-builder\bld_orchestration_landing_page.md:2:id: bld_collaboration_landing_page
.\archetypes\builders\landing-page-builder\bld_orchestration_landing_page.md:5:builder: landing-page-builder
.\archetypes\builders\landing-page-builder\bld_orchestration_landing_page.md:10:tags: [landing_page, builder, examples]
.\archetypes\builders\landing-page-builder\bld_orchestration_landing_page.md:16:keywords: [landing page construction, collaboration landing page, landing_page, builder, examples, landing page builder, hub pages, open graph, crew behavior, related artifacts]
.\archetypes\builders\landing-page-builder\bld_orchestration_landing_page.md:20:  - bld_tools_landing_page
.\archetypes\builders\landing-page-builder\bld_orchestration_landing_page.md:21:  - bld_architecture_landing_page
.\archetypes\builders\landing-page-builder\bld_orchestration_landing_page.md:22:  - bld_memory_landing_page
.\archetypes\builders\landing-page-builder\bld_orchestration_landing_page.md:24:  - bld_output_template_landing_page
.\archetypes\builders\landing-page-builder\bld_orchestration_landing_page.md:42:1. In a crew, landing-page-builder runs LATE (needs tagline, pricing, brand tokens first)
.\archetypes\builders\landing-page-builder\bld_orchestration_landing_page.md:50:id: bld_collaboration_landing_page
.\archetypes\builders\landing-page-builder\bld_orchestration_landing_page.md:76:| [[bld_tools_landing_page]] | upstream | 0.45 |
.\archetypes\builders\landing-page-builder\bld_orchestration_landing_page.md:77:| [[bld_architecture_landing_page]] | upstream | 0.41 |
.\archetypes\builders\landing-page-builder\bld_orchestration_landing_page.md:78:| [[bld_memory_landing_page]] | upstream | 0.41 |
.\archetypes\builders\landing-page-builder\bld_orchestration_landing_page.md:80:| [[bld_output_template_landing_page]] | upstream | 0.37 |
.\archetypes\builders\landing-page-builder\bld_model_landing_page.md:2:id: landing-page-builder
.\archetypes\builders\landing-page-builder\bld_model_landing_page.md:5:builder: landing-page-builder
.\archetypes\builders\landing-page-builder\bld_model_landing_page.md:21:domain: landing_page
.\archetypes\builders\landing-page-builder\bld_model_landing_page.md:31:  - kc_landing_page
.\archetypes\builders\landing-page-builder\bld_model_landing_page.md:32:  - bld_knowledge_card_landing_page
.\archetypes\builders\landing-page-builder\bld_model_landing_page.md:33:  - n00_landing_page_manifest
.\archetypes\builders\landing-page-builder\bld_model_landing_page.md:34:  - bld_schema_landing_page
.\archetypes\builders\landing-page-builder\bld_model_landing_page.md:35:  - bld_tools_landing_page
.\archetypes\builders\landing-page-builder\bld_model_landing_page.md:39:# landing-page-builder
.\archetypes\builders\landing-page-builder\bld_model_landing_page.md:79:id: landing-page-builder
.\archetypes\builders\landing-page-builder\bld_model_landing_page.md:85:python _tools/cex_score.py --apply landing-page-builder.md
.\archetypes\builders\landing-page-builder\bld_model_landing_page.md:94:| Domain | landing_page |
.\archetypes\builders\landing-page-builder\bld_model_landing_page.md:152:agent: bld_system_prompt_landing_page
.\archetypes\builders\landing-page-builder\bld_model_landing_page.md:160:| [[kc_landing_page]] | upstream | 0.55 |
.\archetypes\builders\landing-page-builder\bld_model_landing_page.md:161:| [[bld_knowledge_card_landing_page]] | upstream | 0.49 |
.\archetypes\builders\landing-page-builder\bld_model_landing_page.md:162:| [[n00_landing_page_manifest]] | related | 0.47 |
.\archetypes\builders\landing-page-builder\bld_model_landing_page.md:163:| [[bld_schema_landing_page]] | downstream | 0.47 |
.\archetypes\builders\landing-page-builder\bld_model_landing_page.md:164:| [[bld_tools_landing_page]] | upstream | 0.46 |
.\archetypes\builders\landing-page-builder\bld_memory_landing_page.md:2:id: bld_memory_landing_page
.\archetypes\builders\landing-page-builder\bld_memory_landing_page.md:5:builder: landing-page-builder
.\archetypes\builders\landing-page-builder\bld_memory_landing_page.md:12:tags: [landing_page, builder, examples]
.\archetypes\builders\landing-page-builder\bld_memory_landing_page.md:18:keywords: [landing page construction, memory landing page, landing_page, builder, examples, landing page builder, hub pages, memory types, production log, related artifacts]
.\archetypes\builders\landing-page-builder\bld_memory_landing_page.md:22:  - bld_collaboration_landing_page
.\archetypes\builders\landing-page-builder\bld_memory_landing_page.md:23:  - bld_tools_landing_page
.\archetypes\builders\landing-page-builder\bld_memory_landing_page.md:24:  - bld_output_template_landing_page
.\archetypes\builders\landing-page-builder\bld_memory_landing_page.md:25:  - bld_architecture_landing_page
.\archetypes\builders\landing-page-builder\bld_memory_landing_page.md:26:  - bld_schema_landing_page
.\archetypes\builders\landing-page-builder\bld_memory_landing_page.md:43:id: bld_memory_landing_page
.\archetypes\builders\landing-page-builder\bld_memory_landing_page.md:63:- [20260412_133929] PASS kind=landing_page retries=0 gates=6/6
.\archetypes\builders\landing-page-builder\bld_memory_landing_page.md:64:- [20260415_212614] PASS kind=landing_page retries=0 gates=6/6
.\archetypes\builders\landing-page-builder\bld_memory_landing_page.md:65:- [20260415_212946] PASS kind=landing_page retries=0 gates=6/6
.\archetypes\builders\landing-page-builder\bld_memory_landing_page.md:70:| [[bld_collaboration_landing_page]] | downstream | 0.38 |
.\archetypes\builders\landing-page-builder\bld_memory_landing_page.md:71:| [[bld_tools_landing_page]] | upstream | 0.38 |
.\archetypes\builders\landing-page-builder\bld_memory_landing_page.md:72:| [[bld_output_template_landing_page]] | upstream | 0.35 |
.\archetypes\builders\landing-page-builder\bld_memory_landing_page.md:73:| [[bld_architecture_landing_page]] | upstream | 0.31 |
.\archetypes\builders\landing-page-builder\bld_memory_landing_page.md:74:| [[bld_schema_landing_page]] | upstream | 0.30 |
.\archetypes\builders\landing-page-builder\bld_knowledge_landing_page.md:2:id: bld_knowledge_card_landing_page
.\archetypes\builders\landing-page-builder\bld_knowledge_landing_page.md:5:builder: landing-page-builder
.\archetypes\builders\landing-page-builder\bld_knowledge_landing_page.md:10:tags: [landing_page, builder, examples]
.\archetypes\builders\landing-page-builder\bld_knowledge_landing_page.md:16:keywords: [landing page construction, knowledge card landing page, landing_page, builder, examples, knowledge card, landing page, section psychology, conversion role, static host]
.\archetypes\builders\landing-page-builder\bld_knowledge_landing_page.md:20:  - kc_landing_page
.\archetypes\builders\landing-page-builder\bld_knowledge_landing_page.md:21:  - landing-page-builder
.\archetypes\builders\landing-page-builder\bld_knowledge_landing_page.md:22:  - bld_architecture_landing_page
.\archetypes\builders\landing-page-builder\bld_knowledge_landing_page.md:23:  - bld_tools_landing_page
.\archetypes\builders\landing-page-builder\bld_knowledge_landing_page.md:24:  - bld_collaboration_landing_page
.\archetypes\builders\landing-page-builder\bld_knowledge_landing_page.md:75:| [[kc_landing_page]] | sibling | 0.59 |
.\archetypes\builders\landing-page-builder\bld_knowledge_landing_page.md:76:| [[landing-page-builder]] | downstream | 0.46 |
.\archetypes\builders\landing-page-builder\bld_knowledge_landing_page.md:77:| [[bld_architecture_landing_page]] | downstream | 0.39 |
.\archetypes\builders\landing-page-builder\bld_knowledge_landing_page.md:78:| [[bld_tools_landing_page]] | downstream | 0.39 |
.\archetypes\builders\landing-page-builder\bld_knowledge_landing_page.md:79:| [[bld_collaboration_landing_page]] | downstream | 0.38 |
.\archetypes\builders\landing-page-builder\bld_feedback_landing_page.md:3:id: p11_fb_landing_page
.\archetypes\builders\landing-page-builder\bld_feedback_landing_page.md:7:domain: landing_page
.\archetypes\builders\landing-page-builder\bld_feedback_landing_page.md:9:tags: [feedback, anti-patterns, P11, landing_page]
.\archetypes\builders\landing-page-builder\bld_feedback_landing_page.md:11:keywords: [landing page, never rules, failure modes, step correction, feedback, anti-patterns, landing_page, common failure modes, failure mode, correction protocol]
.\archetypes\builders\landing-page-builder\bld_eval_landing_page.md:2:id: bld_quality_gate_landing_page
.\archetypes\builders\landing-page-builder\bld_eval_landing_page.md:5:builder: landing-page-builder
.\archetypes\builders\landing-page-builder\bld_eval_landing_page.md:10:tags: [landing_page, builder, examples]
.\archetypes\builders\landing-page-builder\bld_eval_landing_page.md:16:keywords: [landing page construction, quality gate landing page, landing_page, builder, examples, bash
.\archetypes\builders\landing-page-builder\bld_eval_landing_page.md:22:  - landing-page-builder
.\archetypes\builders\landing-page-builder\bld_eval_landing_page.md:23:  - landing_page_pet-shop-crm
.\archetypes\builders\landing-page-builder\bld_eval_landing_page.md:24:  - bld_instruction_landing_page
.\archetypes\builders\landing-page-builder\bld_eval_landing_page.md:25:  - landing_page_petshop_crm
.\archetypes\builders\landing-page-builder\bld_config_landing_page.md:2:id: bld_config_landing_page
.\archetypes\builders\landing-page-builder\bld_config_landing_page.md:5:builder: landing-page-builder
.\archetypes\builders\landing-page-builder\bld_config_landing_page.md:14:tags: [landing_page, builder, examples]
.\archetypes\builders\landing-page-builder\bld_config_landing_page.md:20:keywords: [landing page construction, config landing page, landing_page, builder, examples, landing page builder, brains mono, pipeline integration, related artifacts, landing page]
.\archetypes\builders\landing-page-builder\bld_config_landing_page.md:24:  - bld_schema_landing_page
.\archetypes\builders\landing-page-builder\bld_config_landing_page.md:25:  - bld_tools_landing_page
.\archetypes\builders\landing-page-builder\bld_config_landing_page.md:26:  - bld_collaboration_landing_page
.\archetypes\builders\landing-page-builder\bld_config_landing_page.md:27:  - bld_memory_landing_page
.\archetypes\builders\landing-page-builder\bld_config_landing_page.md:77:id: bld_config_landing_page
.\archetypes\builders\landing-page-builder\bld_config_landing_page.md:103:| [[bld_schema_landing_page]] | related | 0.51 |
.\archetypes\builders\landing-page-builder\bld_config_landing_page.md:104:| [[bld_tools_landing_page]] | upstream | 0.41 |
.\archetypes\builders\landing-page-builder\bld_config_landing_page.md:105:| [[bld_collaboration_landing_page]] | downstream | 0.38 |
.\archetypes\builders\landing-page-builder\bld_config_landing_page.md:106:| [[bld_memory_landing_page]] | downstream | 0.37 |
.\archetypes\builders\landing-page-builder\bld_architecture_landing_page.md:2:id: bld_architecture_landing_page
.\archetypes\builders\landing-page-builder\bld_architecture_landing_page.md:5:builder: landing-page-builder
.\archetypes\builders\landing-page-builder\bld_architecture_landing_page.md:10:tags: [landing_page, builder, examples]
.\archetypes\builders\landing-page-builder\bld_architecture_landing_page.md:16:keywords: [landing page construction, architecture landing page, landing_page, builder, examples, ## stack architecture, landing page builder, section component model
.\archetypes\builders\landing-page-builder\bld_architecture_landing_page.md:21:  - bld_collaboration_landing_page
.\archetypes\builders\landing-page-builder\bld_architecture_landing_page.md:22:  - kc_landing_page
.\archetypes\builders\landing-page-builder\bld_architecture_landing_page.md:23:  - bld_tools_landing_page
.\archetypes\builders\landing-page-builder\bld_architecture_landing_page.md:24:  - bld_output_template_landing_page
.\archetypes\builders\landing-page-builder\bld_architecture_landing_page.md:25:  - landing-page-builder
.\archetypes\builders\landing-page-builder\bld_architecture_landing_page.md:95:| [[bld_collaboration_landing_page]] | downstream | 0.45 |
.\archetypes\builders\landing-page-builder\bld_architecture_landing_page.md:96:| [[kc_landing_page]] | upstream | 0.38 |
.\archetypes\builders\landing-page-builder\bld_architecture_landing_page.md:97:| [[bld_tools_landing_page]] | upstream | 0.38 |
.\archetypes\builders\landing-page-builder\bld_architecture_landing_page.md:98:| [[bld_output_template_landing_page]] | upstream | 0.38 |
.\archetypes\builders\landing-page-builder\bld_architecture_landing_page.md:99:| [[landing-page-builder]] | upstream | 0.37 |
.\archetypes\builders\interactive-demo-builder\bld_config_interactive_demo.md:51:| Dependencies | landing_page |
.\archetypes\builders\interactive-demo-builder\bld_config_interactive_demo.md:62:| Dependency landing_page not found | Warn; proceed with defaults |
.\archetypes\builders\pricing-page-builder\bld_orchestration_pricing_page.md:35:| landing_page-builder         | Hero section copy + brand context | YAML    |  
.\archetypes\builders\pricing-page-builder\bld_orchestration_pricing_page.md:41:| landing_page-builder         | Pricing section embed (tier table + CTAs) | YAML |  
.\archetypes\builders\pricing-page-builder\bld_orchestration_pricing_page.md:46:Does NOT handle subscription billing logic (content_monetization-builder), landing_page hero content (landing_page-builder), or payment gateway integration. Pricing page is UI + copy only; business logic lives in monetization layer.
.\archetypes\builders\pricing-page-builder\bld_model_pricing_page.md:44:Excludes: subscription_tier data modeling, landing_page content, backend billing logic  
.\archetypes\builders\pricing-page-builder\bld_model_pricing_page.md:56:1. Produces UI components (tables, CTAs, value props) for pricing pages, not subscription_tier data models or landing_page content.  
.\archetypes\builders\pricing-page-builder\bld_model_pricing_page.md:71:NEVER embed subscription_tier data or landing_page elements.
.\archetypes\builders\referral-program-builder\bld_orchestration_referral_program.md:35:| landing_page-builder      | Campaign landing page spec        | YAML    |  
.\archetypes\builders\referral-program-builder\bld_orchestration_referral_program.md:41:| landing_page-builder      | Referral CTA copy and reward spec | YAML    |  
.\N06_commercial\P03_prompt\discovery_questions_n06.md:23:  - landing_page_template
.\N06_commercial\P03_prompt\discovery_questions_n06.md:190:| [[landing_page_template]] | downstream | 0.22 |
.\N06_commercial\P06_schema\input_schema_content_order.md:101:        - landing_page
.\N06_commercial\P06_schema\input_schema_content_order.md:106:      complete: [blog_post, social_media_set, email_sequence, video_produced_short, podcast_episode, presentation, course_module, ebook_chapter, landing_page]
.\N06_commercial\P06_schema\input_schema_content_order.md:107:      full_factory: [blog_post, social_media_set, video_script, video_produced_short, video_produced_long, podcast_episode, course_module, ebook_chapter, presentation, email_sequence, landing_page]
.\N06_commercial\P06_schema\input_schema_content_order.md:304:        "landing_page": 15,
.\N06_commercial\P06_schema\input_schema_content_order.md:394:  - landing_page
.\_docs\specs\spec_opensource_release_v2.md:226: example: "knowledge_card, agent, workflow, landing_page"
.\_docs\specs\spec_stress_test_toolchain.md:213:| P05 | landing_page, formatter, parser | 3 |
.\_docs\specs\spec_stress_test_toolchain.md:275:| 7 | landing_page | User-facing output |
.\_docs\specs\spec_seed_words.md:50:| design | desenhar, projetar | create | kind=diagram or landing_page or component_map | F6 PRODUCE |
.\_docs\specs\spec_seed_words.md:80:| landing | landing, pagina | create | kind=landing_page, DUAL mode (visual + copy) | F6 PRODUCE |
.\_docs\specs\spec_nucleus_self_assembly.md:436:  landing_page + pitch_deck + press_release + case_study + analyst_briefing
.\_docs\specs\spec_nucleus_interconnection_map.md:166:| landing_page | P05 | launch intent |
.\_docs\specs\spec_nucleus_interconnection_map.md:193:| F1 CONSTRAIN | resolve kind=prompt_template/tagline/landing_page, pillar=P03/P05 |
.\_docs\specs\spec_nucleus_interconnection_map.md:194:| F2 BECOME | load prompt-template-builder or landing-page-builder ISOs |
.\archetypes\builders\tagline-builder\bld_orchestration_tagline.md:23:  - bld_collaboration_landing_page
.\archetypes\builders\tagline-builder\bld_orchestration_tagline.md:34:1. landing-page-builder → hero headline, sub-headline
.\archetypes\builders\tagline-builder\bld_orchestration_tagline.md:77:| [[bld_collaboration_landing_page]] | sibling | 0.42 |
.\archetypes\builders\tagline-builder\bld_model_tagline.md:62:I do NOT handle: full brand books (brand-builder), email sequences (content-monetization), full landing pages (landing-page-builder).
.\archetypes\builders\tagline-builder\bld_architecture_tagline.md:45:3. landing-page-builder: uses recommended tagline as hero headline
.\_docs\specs\spec_n02_part2_schemas_output_quality.md:75:### 3.6 output_landing_page.md
.\N06_commercial\P05_output\report_intent_resolution_moat.md:53:  F1 CONSTRAIN  |-> kind=landing_page, pillar=P05, schema loaded, max_bytes=15360
.\N06_commercial\P05_output\report_intent_resolution_moat.md:54:  F2 BECOME     |-> landing-page-builder loaded (13 ISOs), conversion lens active
.\N06_commercial\P05_output\report_intent_resolution_moat.md:169:| **L1: Kind Resolution** | "landing page" -> kind=landing_page, pillar=P05 | Taxonomy mapping saves 15 min research | **Free** |
.\N01_intelligence\P01_knowledge\atlas\atom_10_haystack_vercel.md:1326:| useChat | P05 Output | landing_page | UI state management |
.\N06_commercial\P01_knowledge\mental_model_revenue_flywheel.md:55:| Organic search | SEO content funnel | landing_page | P05 landing pages |
.\N06_commercial\P01_knowledge\mental_model_revenue_flywheel.md:59:| Paid | Retargeting + intent | landing_page + roi_calculator | pricing page + calculator |
.\N06_commercial\P05_output\partner_listing_cex_ecosystem.md:135:| CEX kinds served | `visual_workflow`, `landing_page` (design assets), `pitch_deck` |
.\N06_commercial\P05_output\outreach_wave1_top20.md:470:O resultado pratico: voce digita "/build landing_page" e CEX produz um artefato
.\N06_commercial\P05_output\outreach_wave1_top20.md:951:Practical demo: "/build landing_page" produces a complete, quality-gated artifact
.\N06_commercial\P05_output\outreach_wave1_top20.md:1207:| Demo GIF showing `/build landing_page` (30 sec) | REQUIRED | Record with asciinema; show 8F trace |
.\N01_intelligence\P01_knowledge\atlas\atom_05_semantic_kernel.md:39:  - ex_landing_page_admin_dashboard
.\N01_intelligence\P01_knowledge\atlas\atom_05_semantic_kernel.md:40:  - p09_lpt_landing_page_template
.\N01_intelligence\P01_knowledge\atlas\atom_05_semantic_kernel.md:1152:| [[ex_landing_page_admin_dashboard]] | downstream | 0.19 |
.\N01_intelligence\P01_knowledge\atlas\atom_05_semantic_kernel.md:1153:| [[p09_lpt_landing_page_template]] | downstream | 0.19 |
.\archetypes\builders\team-charter-builder\bld_eval_team_charter.md:87:| 2 | landing_page | P05/brand/ | N02 | 2026-04-28 |
.\N06_commercial\P05_output\intent_resolution_depth_spec.md:52:| **L2** | Kind resolution | Map object to CEX kind (300 kinds), pillar (12 pillars), and responsible nucleus (N01-N06). | Taxonomy auto-discovery. User says "landing page" -> kind=landing_page, pillar=P05, nucleus=N03. Saves 15 min research. | **Free** | R$0.00 |
.\N06_commercial\P05_output\funnel_content_factory.md:331:| Landing page: tripwire | N03 | HTML | Template: landing-page-builder |
.\N06_commercial\P05_output\funnel_content_factory.md:332:| Landing page: core offer | N03 | HTML | Template: landing-page-builder |
.\archetypes\builders\supervisor-builder\bld_eval_supervisor.md:96:builders: [research-builder, content-builder, marketing-builder, landing-page-builder]
.\archetypes\builders\supervisor-builder\bld_eval_supervisor.md:107:    builders: [landing-page-builder]
.\archetypes\builders\supervisor-builder\bld_eval_supervisor.md:113:  landing-page-builder: abort
.\archetypes\builders\supervisor-builder\bld_eval_supervisor.md:130:| landing-page-builder | N03 | Final landing page assembly |
.\archetypes\builders\supervisor-builder\bld_eval_supervisor.md:134:Wave 3: landing-page-builder -> signal_launch_ready
.\N00_genesis\P12_orchestration\workflows\content_factory\p12_wf_cf_publish_hotmart.md:75:- **Signal**: landing_page_complete
.\N06_commercial\P05_output\commercial_readiness_20260414c.md:191:| Inbound marketing artifacts | landing_page + content_monetization | [OK] Wave 1-4 |
.\N06_commercial\P05_output\commercial_readiness_20260414c.md:314:| Landing page (Wave 1-4) | [OK] | N02 | landing_page + content_monetization |
.\N06_commercial\P05_output\commercial_readiness_20260414b.md:81:| tagline | P03 | Brand copy hook | landing_page + content_monetization are PRO |
.\N06_commercial\P05_output\commercial_readiness_20260414b.md:141:| landing_page | P05 | Conversion-optimized page | A/B copy variants baked in |
.\N06_commercial\P05_output\commercial_readiness_20260414.md:68:| tagline | P03 | Brand copy hook | landing_page + content_monetization are PRO |
.\N06_commercial\P05_output\commercial_readiness_20260414.md:124:| landing_page | P05 | Conversion-optimized page | A/B copy variants baked in |
.\N06_commercial\P05_output\commercial_readiness_20260414.md:309:| 3 | Build landing_page artifact for CEX itself | N02 | +5pp |
.\N06_commercial\P05_output\commercial_readiness_20260413.md:60:| tagline | P03 | Brand copy hook | landing_page + content_monetization PRO |
.\N06_commercial\P05_output\commercial_readiness_20260413.md:114:| landing_page | P05 | Conversion-optimized page | A/B copy variants baked in |
.\N06_commercial\P05_output\commercial_readiness_20260413.md:238:| Pricing page | No CEX pricing page exists | 5% | No subscription_tier kind, no landing_page built |
.\N06_commercial\P05_output\commercial_readiness_20260413.md:250:4. Build landing_page artifact for CEX itself (N02 task)
.\N06_commercial\agent_card_n06.md:76:| `landing_page` | P05 | `p05_lp_{{page}}.md` | Pricing pages, sales pages, conversion funnels |
.\docs\skill-catalog.md:159:- `/build landing page for SaaS product` -> kind=landing_page, N02
.\N00_genesis\P12_orchestration\crews\p12_ct_cex_full_grid.md:50:| copywriter | N02 | Creative Lust | produce campaign copy + landing pages | prompt-template-builder, landing-page-builder | N05, N06 |
.\N00_genesis\P12_orchestration\kind_team_charter\kind_manifest_n00.md:78:success_criteria: ["landing_page live", "3 ad variants approved", "pricing page complete"]
.\N00_genesis\P03_prompt\layers\p03_pc_cex_universal.md:172:| landing_page | N03 | landing page, web page | landing page, pagina web | create |
.\N01_intelligence\P05_output\intent_resolution_benchmark.md:179:    question: "Did you mean: (a) workflow, (b) landing_page, (c) prompt_template?"
.\N01_intelligence\P05_output\intent_resolution_benchmark.md:260:| "X for Y" (intent + domain) | 1 intent, domain slot filled | None | "pricing page for SaaS" -> N03: landing_page (domain: SaaS) |
.\N01_intelligence\P05_output\intent_resolution_benchmark.md:308:| EN-14 | "make onboarding smooth" | workflow | P12 | N03 | Hard | Vague: "smooth" is subjective. "onboarding" -> workflow? landing_page? |
.\N01_intelligence\P05_output\intent_resolution_benchmark.md:310:| EN-16 | "set up the pricing tiers" | content_monetization | P11 | N06 | Medium | "pricing tiers" -> content_monetization or landing_page? |
.\N01_intelligence\P05_output\intent_resolution_benchmark.md:313:| EN-19 | "research competitors AND build a pricing page" | COMPOUND: knowledge_card + landing_page | P01 + P05 | N01 + N03 | Hard | Explicit compound. Must decompose into 2 tasks |
.\N01_intelligence\P05_output\intent_resolution_benchmark.md:331:| PT-07 | "melhorar a landing page" | landing_page | P05 | N03 | Easy | "landing page" exact match, "melhorar" = improve verb |
.\N01_intelligence\P05_output\intent_resolution_benchmark.md:343:| PT-19 | "criar template de email e landing page" | COMPOUND: prompt_template + landing_page | P03 + P05 | N03 + N03 | Hard | Explicit compound. Same nucleus, 2 kinds |
.\docs\Kinds.md:7:Think of a kind as a strongly-typed class for knowledge. Just as a programming language has `int`, `string`, and `boolean`, CEXAI has `knowledge_card`, `agent`, `landing_page`, and 297 others.
.\docs\Kinds.md:94:| `landing_page` | Complete web landing page |
.\docs\Kinds.md:198:"make me a landing page"     --> kind=landing_page, pillar=P05
.\docs\index.html:1194:            <tr><td><strong>P05</strong></td><td>Output</td><td><code>landing_page</code>, <code>formatter</code>, <code>parser</code>, <code>diagram</code></td></tr>
.\N00_genesis\P03_prompt\kind_webinar_script\kind_manifest_n00.md:85:- `landing_page` (P05) -- registration page that feeds attendees into the webinar
.\docs\glossary.md:198:- **Output**: A resolved tuple: `{kind: landing_page, pillar: P05, nucleus: N03, verb: create}`.
.\N00_genesis\P03_prompt\kind_tagline\kind_manifest_n00.md:79:- `landing_page` (P05) -- primary deployment surface for the tagline artifact
.\docs\Architecture.md:15:| P05 | Output | Production artifacts, rendered output | `landing_page`, `output_template`, `diagram` |
.\docs\concepts.md:15:This is where free-form user input becomes a typed tuple: `{kind, pillar, nucleus, verb}`. If the user says "make me a landing page," F1 resolves it to `kind=landing_page, pillar=P05, nucleus=N03`.
.\docs\concepts.md:135:Examples of kinds: `knowledge_card`, `agent`, `prompt_template`, `landing_page`, `workflow`, `guardrail`, `crew_template`, `scoring_rubric`, `mcp_server`, `entity_memory`.
.\docs\concepts.md:149:Each kind has a primary pillar. `knowledge_card` lives in P01. `agent` lives in P02. `landing_page` lives in P05. The mapping is defined in `kinds_meta.json` and enforced by F1 CONSTRAIN.
.\docs\concepts.md:280:    - N03: build landing page       (kind: landing_page, P05)
.\docs\8F Pipeline.md:24:F1 is where intent resolution happens. The user says "make me a landing page" and F1 resolves it to `kind=landing_page, pillar=P05`.
.\docs\8F Pipeline.md:164:F1 CONSTRAIN  --> kind=landing_page, pillar=P05, schema loaded, constraints set
.\docs\8F Pipeline.md:165:F2 BECOME     --> landing-page-builder loaded (12 ISOs), sin lens injected
.\docs\Commands.md:91:/build landing_page for developer tools product
.\docs\cli-reference.md:1132:**Example:** `python _tools/cex_preflight_mcp.py --kind landing_page --task "SaaS pricing page" --gather`
.\N00_genesis\boot\mentor_context.md:225:| landing_page | Production-ready landing page (12 sections, responsive) |
.\N00_genesis\P03_prompt\kind_constraint_spec\kind_manifest_n00.md:61:id: cs_landing_page_gen
.\N00_genesis\P01_knowledge\library\index.yaml:2270:  kc_landing_page:
.\N00_genesis\P01_knowledge\library\index.yaml:2271:    path: P01_knowledge\library\kind\kc_landing_page.md
.\N00_genesis\P11_feedback\kind_ab_test_config\kind_manifest_n00.md:64:id: ab_landing_page_cta_001
.\N00_genesis\P01_knowledge\library\frontend\kc_tailwind_patterns.md:16:  - landing_page_pet-shop-crm
.\N00_genesis\P01_knowledge\library\frontend\kc_tailwind_patterns.md:17:  - landing_page_petshop_crm
.\N00_genesis\P01_knowledge\library\frontend\kc_tailwind_patterns.md:20:  - p09_lpt_landing_page_template
.\N00_genesis\P01_knowledge\library\frontend\kc_tailwind_patterns.md:169:| [[landing_page_pet-shop-crm]] | downstream | 0.54 |
.\N00_genesis\P01_knowledge\library\frontend\kc_tailwind_patterns.md:170:| [[landing_page_petshop_crm]] | downstream | 0.53 |
.\N00_genesis\P01_knowledge\library\frontend\kc_tailwind_patterns.md:173:| [[p09_lpt_landing_page_template]] | downstream | 0.48 |
.\N00_genesis\P11_feedback\ex_sales_playbook_content.md:27:  - ex_landing_page_b2b_generic
.\N00_genesis\P11_feedback\ex_sales_playbook_content.md:203:| [[ex_landing_page_b2b_generic]] | upstream | 0.19 |
.\N00_genesis\P11_feedback\ex_roi_calculator_content.md:90:    "landing_page": 6.0
.\N00_genesis\P11_feedback\ex_roi_calculator_content.md:100:    "landing_page": 0.5
.\N00_genesis\P02_model\kind_router\kind_manifest_n00.md:74:  - condition: "kind in [agent, software_project, landing_page]"
.\N00_genesis\P01_knowledge\examples\p01_knowledge_card_create_knowledge_card_about_conversion_copywriting_framework.md:29:  related: [p01_kc_landing_page_optimization, p01_kc_email_sequence_patterns]
.\N00_genesis\P01_knowledge\examples\p01_knowledge_card_create_knowledge_card_about_conversion_copywriting_framework.md:35:  - landing_page_template
.\N00_genesis\P01_knowledge\examples\p01_knowledge_card_create_knowledge_card_about_conversion_copywriting_framework.md:123:- Related: p01_kc_landing_page_optimization, p01_kc_email_sequence_patterns
.\N00_genesis\P01_knowledge\examples\p01_knowledge_card_create_knowledge_card_about_conversion_copywriting_framework.md:130:| [[landing_page_template]] | downstream | 0.27 |
.\N00_genesis\P01_knowledge\examples\ex_knowledge_card_tag_grading_structured_data.md:33:  - n00_landing_page_manifest
.\N00_genesis\P01_knowledge\examples\ex_knowledge_card_tag_grading_structured_data.md:121:| [[n00_landing_page_manifest]] | sibling | 0.23 |
.\N00_genesis\P01_knowledge\examples\p01_kc_cex_project_overview.md:63:| P05 | Output | landing_page, output_template, diagram |
.\N00_genesis\P01_knowledge\examples\ex_knowledge_card_multi_stack.md:30:  - bld_instruction_landing_page
.\N00_genesis\P01_knowledge\examples\ex_knowledge_card_multi_stack.md:31:  - kc_landing_page
.\N00_genesis\P01_knowledge\examples\ex_knowledge_card_multi_stack.md:32:  - bld_knowledge_card_landing_page
.\N00_genesis\P01_knowledge\examples\ex_knowledge_card_multi_stack.md:132:| [[bld_instruction_landing_page]] | downstream | 0.19 |
.\N00_genesis\P01_knowledge\examples\ex_knowledge_card_multi_stack.md:133:| [[kc_landing_page]] | sibling | 0.17 |
.\N00_genesis\P01_knowledge\examples\ex_knowledge_card_multi_stack.md:134:| [[bld_knowledge_card_landing_page]] | sibling | 0.16 |
.\N05_operations\P05_output\report_intent_resolution_testing.md:36:| 1 | `make me a landing page` | cria | [] | generic | landing_page | FAIL | 1.79ms |
.\N05_operations\P05_output\report_intent_resolution_testing.md:83:| 1 | `landing page` | landing_page | 3.554 | PASS | 18.8ms |
.\N05_operations\P05_output\report_intent_resolution_testing.md:96:| 14 | `landing_page` | landing_page | 3.554 | PASS | 19.3ms |
.\N05_operations\P05_output\report_intent_resolution_testing.md:153:| `landing page` | landing_page | generic | EN loan word not in OBJECT_TO_KINDS |
.\N05_operations\P05_output\report_intent_resolution_testing.md:209:embedder_provider, invariant, landing_page, memory_type, model_provider,
.\N05_operations\P05_output\report_intent_resolution_testing.md:312:"landing": [("landing_page", "P05", "PRODUCE")],
.\N05_operations\P05_output\report_intent_resolution_testing.md:313:"page": [("landing_page", "P05", "PRODUCE")],
.\N05_operations\P05_output\report_intent_resolution_testing.md:314:"landing_page": [("landing_page", "P05", "PRODUCE")],
.\N05_operations\P05_output\intent_resolution_fixes_results.md:43:- Added 24 previously unreachable kinds (citation, compression_config, content_monetization, context_window_config, embedder_provider, invariant, landing_page, memory_type, model_provider, multi_modal_config, prompt_cache, reasoning_trace, research_pipeline, session_backend, skill, social_publisher, software_project, supabase_data_layer, supervisor, tagline, toolkit, trace_config, vector_store, workflow_primitive)
.\N05_operations\P05_output\intent_resolution_fixes_results.md:88:| `make me a landing page` | make | landing_page | 1.0 | exact | PASS |
.\N05_operations\P05_output\intent_resolution_fixes_results.md:94:| `landinng page` (typo) | cria | landing_page | 1.0 | exact | PASS |
.\N00_genesis\P01_knowledge\examples\p04_research_pipeline_create_agent_for_marketing_nucleus.md:41:- content_type: `social_post | ad_copy | landing_page | email | blog | video_script`
.\N00_genesis\P01_knowledge\examples\p06_input_schema_create_schema_contract_for_marketing_data_model.md:77:    description: "Requested output formats: text | image | video | carousel | email | landing_page"
.\N00_genesis\P01_knowledge\examples\p06_input_schema_create_schema_contract_for_marketing_data_model.md:106:    content_formats: ["text", "email", "landing_page"]
.\N00_genesis\P01_knowledge\examples\p06_input_schema_create_schema_contract_for_marketing_data_model.md:151:| 11 | content_formats | list | NO | ["text"] | Output formats: text, image, video, carousel, email, landing_page |
.\N00_genesis\P01_knowledge\examples\p06_input_schema_create_schema_contract_for_marketing_data_model.md:165:| content_formats | Each in: text, image, video, carousel, email, landing_page |
.\N00_genesis\P01_knowledge\examples\p06_input_schema_create_schema_contract_for_marketing_data_model.md:190:  "content_formats": ["text", "email", "landing_page"],
.\N00_genesis\P01_knowledge\library\domain\patterns\kc_seo_technical.md:21:  - landing-page-builder
.\N00_genesis\P01_knowledge\library\domain\patterns\kc_seo_technical.md:22:  - n00_landing_page_manifest
.\N00_genesis\P01_knowledge\library\domain\patterns\kc_seo_technical.md:23:  - bld_schema_landing_page
.\N00_genesis\P01_knowledge\library\domain\patterns\kc_seo_technical.md:102:| [[landing-page-builder]] | downstream | 0.23 |
.\N00_genesis\P01_knowledge\library\domain\patterns\kc_seo_technical.md:103:| [[n00_landing_page_manifest]] | sibling | 0.23 |
.\N00_genesis\P01_knowledge\library\domain\patterns\kc_seo_technical.md:104:| [[bld_schema_landing_page]] | downstream | 0.22 |
.\N00_genesis\P01_knowledge\library\domain\meta\kc_cex_as_digital_asset.md:158:- **F1 CONSTRAIN**: Resolves kind=landing_page, loads P05 schema, sets constraints (max bytes, naming pattern, required sections).
.\N00_genesis\P01_knowledge\library\domain\meta\kc_cex_as_digital_asset.md:159:- **F2 BECOME**: Loads the landing-page-builder (13 ISOs), activates the builder's specialist identity and construction patterns.
.\N00_genesis\P01_knowledge\library\domain\meta\kc_artificial_sins.md:67:| N03 | **Opus** | **1M** | claude | P02, P05, P06, P08 | agent, landing_page, schema, component_map, interface | 2 | builder_bootstrap, kind_genesis |
.\N00_genesis\P01_knowledge\library\domain\meta\kc_8f_stress_tests.md:41:**Expected trace**: F1 fan-out → 3 kinds (landing_page, content_monetization, agent). F3 injects pet shop domain + brand. F4 disambiguates scope + GDP gate. F7 gates each >= 8.0.
.\N00_genesis\P01_knowledge\library\domain\meta\kc_8f_stress_tests.md:43:**Outputs**: `landing_page_petshop_crm.md` (P05) + `content_monetization_petshop.md` (P11) + `agent_petshop_crm.md` (P02). All must compile.
.\N00_genesis\P01_knowledge\library\integration\kc_typst_patterns.md:26:  - bld_quality_gate_landing_page
.\N00_genesis\P01_knowledge\library\integration\kc_typst_patterns.md:268:| [[bld_quality_gate_landing_page]] | downstream | 0.16 |
.\N00_genesis\P01_knowledge\library\kind\kc_code_of_conduct.md:12:keywords: [email_sequence_template, n06_kc_icp_frameworks, kc_competitive_matrix, landing_page_template, n05_operations, n04_knowledge, brand_bootstrap, p03_sp_kind_builder, bld_examples_webinar_script, e2e_gold_docs_marketing]
.\N04_knowledge\P05_output\output_intent_resolution_coverage.md:49:- `kc_landing_page.md` -- newer kind, non-standard frontmatter
.\N04_knowledge\P05_output\output_intent_resolution_coverage.md:53:- `kc_landing_page.md`
.\N00_genesis\P01_knowledge\library\kind\kc_landing_page.md:2:id: kc_landing_page
.\N00_genesis\P01_knowledge\library\kind\kc_landing_page.md:29:  - bld_knowledge_card_landing_page
.\N00_genesis\P01_knowledge\library\kind\kc_landing_page.md:30:  - landing-page-builder
.\N00_genesis\P01_knowledge\library\kind\kc_landing_page.md:31:  - bld_architecture_landing_page
.\N00_genesis\P01_knowledge\library\kind\kc_landing_page.md:32:  - n00_landing_page_manifest
.\N00_genesis\P01_knowledge\library\kind\kc_landing_page.md:33:  - bld_tools_landing_page
.\N00_genesis\P01_knowledge\library\kind\kc_landing_page.md:35:# Knowledge Card: landing_page
.\N00_genesis\P01_knowledge\library\kind\kc_landing_page.md:44:`landing-page-builder` (13 ISOs) — Pillar P05
.\N00_genesis\P01_knowledge\library\kind\kc_landing_page.md:76:- **Artifact ID**: `kc_landing_page`
.\N00_genesis\P01_knowledge\library\kind\kc_landing_page.md:90:| [[bld_knowledge_card_landing_page]] | sibling | 0.56 |
.\N00_genesis\P01_knowledge\library\kind\kc_landing_page.md:91:| [[landing-page-builder]] | downstream | 0.49 |
.\N00_genesis\P01_knowledge\library\kind\kc_landing_page.md:92:| [[bld_architecture_landing_page]] | downstream | 0.40 |
.\N00_genesis\P01_knowledge\library\kind\kc_landing_page.md:93:| [[n00_landing_page_manifest]] | sibling | 0.40 |
.\N00_genesis\P01_knowledge\library\kind\kc_landing_page.md:94:| [[bld_tools_landing_page]] | downstream | 0.38 |
.\N04_knowledge\P01_knowledge\mental_model_cex_architecture.md:70:| P05 Output | Production artifacts | `landing_page`, `diagram`, `formatter` |
.\N04_knowledge\P01_knowledge\kc_sdk_coverage_gap.md:67:| landing_page | Marketing conversion page | HTML render + deploy |
.\N04_knowledge\P01_knowledge\kc_sdk_coverage_gap.md:158:    html.py          -- landing_page, pricing_page, onboarding_flow
.\N00_genesis\P01_knowledge\library\kind\kc_pricing_page.md:27:  related: [kc_subscription_tier, kc_landing_page, kc_ai_saas_monetization]
.\N00_genesis\P01_knowledge\library\kind\kc_pricing_page.md:101:| `landing_page` (P05) | Pricing section or standalone embed |
.\N00_genesis\P05_output\ex_landing_page_admin_dashboard.md:3:kind: landing_page
.\N00_genesis\P05_output\ex_landing_page_admin_dashboard.md:15:tags: [commerce, template, distillation, admin, landing_page]
.\N00_genesis\P05_output\examples\p05_landing_page_pet_shop_crm.md:2:id: landing_page_pet-shop-crm
.\N00_genesis\P05_output\examples\p05_landing_page_pet_shop_crm.md:3:kind: landing_page
.\N00_genesis\P05_output\examples\p05_landing_page_pet_shop_crm.md:9:author: landing-page-builder
.\N00_genesis\P05_output\examples\p05_landing_page_pet_shop_crm.md:22:  - landing_page_petshop_crm
.\N00_genesis\P05_output\examples\p05_landing_page_pet_shop_crm.md:23:  - p09_lpt_landing_page_template
.\N00_genesis\P05_output\examples\p05_landing_page_pet_shop_crm.md:26:  - ex_landing_page_admin_dashboard
.\N00_genesis\P05_output\examples\p05_landing_page_pet_shop_crm.md:192:| [[landing_page_petshop_crm]] | sibling | 0.87 |
.\N00_genesis\P05_output\examples\p05_landing_page_pet_shop_crm.md:193:| [[p09_lpt_landing_page_template]] | downstream | 0.61 |
.\N00_genesis\P05_output\examples\p05_landing_page_pet_shop_crm.md:196:| [[ex_landing_page_admin_dashboard]] | sibling | 0.54 |
.\N00_genesis\P05_output\examples\landing_page_petshop_crm.md:2:id: landing_page_petshop_crm
.\N00_genesis\P05_output\examples\landing_page_petshop_crm.md:3:kind: landing_page
.\N00_genesis\P05_output\examples\landing_page_petshop_crm.md:9:author: landing-page-builder
.\N00_genesis\P05_output\examples\landing_page_petshop_crm.md:22:  - landing_page_pet-shop-crm
.\N00_genesis\P05_output\examples\landing_page_petshop_crm.md:24:  - p09_lpt_landing_page_template
.\N00_genesis\P05_output\examples\landing_page_petshop_crm.md:26:  - ex_landing_page_admin_dashboard
.\N00_genesis\P05_output\examples\landing_page_petshop_crm.md:197:| [[landing_page_pet-shop-crm]] | sibling | 0.87 |
.\N00_genesis\P05_output\examples\landing_page_petshop_crm.md:199:| [[p09_lpt_landing_page_template]] | downstream | 0.63 |
.\N00_genesis\P05_output\examples\landing_page_petshop_crm.md:201:| [[ex_landing_page_admin_dashboard]] | sibling | 0.55 |
.\N04_knowledge\P01_knowledge\faq_entry_cex_common_questions.md:60:of a specific kind (e.g., `knowledge_card`, `agent`, `landing_page`).
.\N04_knowledge\P01_knowledge\faq_entry_cex_common_questions.md:145:| P05 Output | `landing_page`, `contributor_guide`, `quickstart_guide` |
.\N00_genesis\P05_output\kind_user_journey\kind_manifest_n00.md:17:  - n00_landing_page_manifest
.\N00_genesis\P05_output\kind_user_journey\kind_manifest_n00.md:77:- `landing_page` (P05) -- primary artifact at the awareness/acquisition stage
.\N00_genesis\P05_output\kind_user_journey\kind_manifest_n00.md:87:| [[n00_landing_page_manifest]] | sibling | 0.36 |
.\N00_genesis\P05_output\kind_index.md:42:| `landing_page` | Complete production-ready landing page with 12 sections, responsive, d | N02 | `landing_page-builder` |
.\N00_genesis\P05_output\kind_pricing_page\kind_manifest_n00.md:14:  - n00_landing_page_manifest
.\N00_genesis\P05_output\kind_pricing_page\kind_manifest_n00.md:78:- `landing_page` (P05) -- links to pricing page from the main CTA
.\N00_genesis\P05_output\kind_pricing_page\kind_manifest_n00.md:86:| [[n00_landing_page_manifest]] | sibling | 0.46 |
.\N00_genesis\P07_evals\kind_unit_eval\kind_manifest_n00.md:62:id: unit_eval_intent_resolver_landing_page
.\N00_genesis\P07_evals\kind_unit_eval\kind_manifest_n00.md:66:title: "Intent Resolver -- landing_page classification unit eval"
.\N00_genesis\P07_evals\kind_unit_eval\kind_manifest_n00.md:75:  kind: landing_page
.\N00_genesis\P05_output\kind_case_study\kind_manifest_n00.md:79:- `landing_page` (P05) -- embeds case study excerpts as social proof
.\N00_genesis\P05_output\kind_app_directory_entry\kind_manifest_n00.md:13:  - n00_landing_page_manifest
.\N00_genesis\P05_output\kind_app_directory_entry\kind_manifest_n00.md:77:- `landing_page` (P05) -- full conversion page; directory entry links there
.\N00_genesis\P05_output\kind_app_directory_entry\kind_manifest_n00.md:84:| [[n00_landing_page_manifest]] | sibling | 0.44 |
.\N00_genesis\P05_output\ex_pricing_page_b2b_generic.md:24:  - ex_landing_page_b2b_generic
.\N00_genesis\P05_output\ex_pricing_page_b2b_generic.md:170:| [[ex_landing_page_b2b_generic]] | related | 0.33 |
.\N00_genesis\P05_output\kind_landing_page\kind_manifest_n00.md:2:id: n00_landing_page_manifest
.\N00_genesis\P05_output\kind_landing_page\kind_manifest_n00.md:10:tags: [manifest, landing_page, p05, n00, archetype, template]
.\N00_genesis\P05_output\kind_landing_page\kind_manifest_n00.md:14:  - bld_schema_landing_page
.\N00_genesis\P05_output\kind_landing_page\kind_manifest_n00.md:17:  - landing-page-builder
.\N00_genesis\P05_output\kind_landing_page\kind_manifest_n00.md:32:| kind | string | yes | Always `landing_page` |
.\N00_genesis\P05_output\kind_landing_page\kind_manifest_n00.md:50:`archetypes/builders/landing_page-builder/`
.\N00_genesis\P05_output\kind_landing_page\kind_manifest_n00.md:52:Run: `python _tools/cex_8f_runner.py "your intent" --kind landing_page --execute`
.\N00_genesis\P05_output\kind_landing_page\kind_manifest_n00.md:63:id: landing_page_cex_main
.\N00_genesis\P05_output\kind_landing_page\kind_manifest_n00.md:64:kind: landing_page
.\N00_genesis\P05_output\kind_landing_page\kind_manifest_n00.md:85:| [[bld_schema_landing_page]] | downstream | 0.47 |
.\N00_genesis\P05_output\kind_landing_page\kind_manifest_n00.md:88:| [[landing-page-builder]] | related | 0.38 |
.\N00_genesis\P05_output\ex_output_validator_publishable_html.md:20:  - bld_quality_gate_landing_page
.\N00_genesis\P05_output\ex_output_validator_publishable_html.md:51:| [[bld_quality_gate_landing_page]] | downstream | 0.17 |
.\N00_genesis\P05_output\ex_landing_page_b2b_generic.md:2:id: ex_landing_page_b2b_generic
.\N00_genesis\P05_output\ex_landing_page_b2b_generic.md:3:kind: landing_page
.\N00_genesis\P05_output\ex_landing_page_b2b_generic.md:26:  - landing-page-builder
.\N00_genesis\P05_output\ex_landing_page_b2b_generic.md:27:  - bld_instruction_landing_page
.\N00_genesis\P05_output\ex_landing_page_b2b_generic.md:28:  - kc_landing_page
.\N00_genesis\P05_output\ex_landing_page_b2b_generic.md:142:| [[landing-page-builder]] | related | 0.24 |
.\N00_genesis\P05_output\ex_landing_page_b2b_generic.md:143:| [[bld_instruction_landing_page]] | upstream | 0.23 |
.\N00_genesis\P05_output\ex_landing_page_b2b_generic.md:144:| [[kc_landing_page]] | upstream | 0.22 |
.\N00_genesis\P07_evals\kind_golden_test\kind_manifest_n00.md:70:input_fixture: "tests/golden/intent_build_landing_page.yaml"
.\N00_genesis\P07_evals\kind_golden_test\kind_manifest_n00.md:74:  kind: landing_page
.\N00_genesis\P08_architecture\kind_agent_card\kind_manifest_n00.md:48:- Defining capability boundaries for a specialized builder (e.g. landing-page-builder)
.\N00_genesis\P08_architecture\ex_component_map_admin_dashboard.md:18:  - bld_tools_landing_page
.\N00_genesis\P08_architecture\ex_component_map_admin_dashboard.md:19:  - landing-page-builder
.\N00_genesis\P08_architecture\ex_component_map_admin_dashboard.md:20:  - bld_memory_landing_page
.\N00_genesis\P08_architecture\ex_component_map_admin_dashboard.md:29:- You have the landing page spec (`ex_landing_page_admin_dashboard.md`) and need to break it into buildable units.
.\N00_genesis\P08_architecture\ex_component_map_admin_dashboard.md:101:- `ex_landing_page_admin_dashboard.md`
.\N00_genesis\P08_architecture\ex_component_map_admin_dashboard.md:109:| [[bld_tools_landing_page]] | upstream | 0.19 |
.\N00_genesis\P08_architecture\ex_component_map_admin_dashboard.md:110:| [[landing-page-builder]] | upstream | 0.18 |
.\N00_genesis\P08_architecture\ex_component_map_admin_dashboard.md:111:| [[bld_memory_landing_page]] | downstream | 0.18 |
.\N00_genesis\P01_knowledge\library\kind\kc_tagline.md:51:- Consumed by: landing-page-builder (hero headline)
.\N00_genesis\P04_tools\examples\ex_browser_tool_design_extractor.md:39:  - bld_architecture_landing_page
.\N00_genesis\P04_tools\examples\ex_browser_tool_design_extractor.md:145:| [[bld_architecture_landing_page]] | downstream | 0.22 |
.\N03_engineering\agent_card_n03.md:71:| P05 Output | 5 | formatter, landing_page, output_validator, parser, response_format |
.\N03_engineering\P06_schema\kind_cex_artifact_type.md:57:| P05 | Output | landing_page, output_template, formatter, parser | ~15 |
.\N02_marketing\agent_card_n02.md:51:| `artifacts/` | 3 | `email_sequence_template.md` + `landing_page_template.md` + `ad_copy_template.md` |
.\N02_marketing\agent_card_n02.md:89:| `landing_page` | — | custom | ✅ landing-page-builder |
.\N02_marketing\agent_card_n02.md:280:| product_launch | designer | landing-page-builder |
.\N02_marketing\ex_prompt_template_media_kit_copy.md:24:  - bld_collaboration_landing_page
.\N02_marketing\ex_prompt_template_media_kit_copy.md:25:  - n00_landing_page_manifest
.\N02_marketing\ex_prompt_template_media_kit_copy.md:26:  - bld_tools_landing_page
.\N02_marketing\ex_prompt_template_media_kit_copy.md:28:  - bld_output_template_landing_page
.\N02_marketing\ex_prompt_template_media_kit_copy.md:67:| [[bld_collaboration_landing_page]] | downstream | 0.25 |
.\N02_marketing\ex_prompt_template_media_kit_copy.md:68:| [[n00_landing_page_manifest]] | downstream | 0.23 |
.\N02_marketing\ex_prompt_template_media_kit_copy.md:69:| [[bld_tools_landing_page]] | downstream | 0.23 |
.\N02_marketing\ex_prompt_template_media_kit_copy.md:71:| [[bld_output_template_landing_page]] | downstream | 0.22 |
.\N03_engineering\P01_knowledge\kc_intent_resolution_map.md:115:| landing_page | N03 | landing-page-builder | "landing page", "product page", "marketing page", "conversion page" | "landing page", "pagina de produto", "pagina de conversao" | lp, page |
.\N03_engineering\P01_knowledge\kc_intent_resolution_map.md:219:| N03 (Builder) | agent, agent_card, agent_package, axiom, chain, component_map, constraint_spec, context_window_config, dag, decision_record, diagram, enum_def, fallback_chain, formatter, guardrail, handoff_protocol, input_schema, instruction, interface, invariant, landing_page, lens, lifecycle_rule, memory_scope, mental_model, model_card, naming_rule, output_validator, parser, pattern, prompt_template, prompt_version, quality_gate, reasoning_trace, response_format, router, skill, supervisor, system_prompt, type_def, validation_schema, validator, workflow, workflow_primitive, action_prompt | 45 |
.\N03_engineering\P02_model\agent_package_n03.md:119:    - landing_page
.\N02_marketing\P07_evals\scoring_rubric_marketing.md:12:target_kinds: [html_page, landing_page, component, email_template, ad_copy, social_post, visual_report]
.\N02_marketing\P07_evals\scoring_rubric_marketing.md:27:calibration_set: [golden_landing_page_dual_01, golden_component_visual_01, golden_ad_copy_01]
.\N02_marketing\P12_orchestration\workflow_marketing.md:20:tags: [workflow, visual-frontend, marketing, html, tailwind, copywriting, N02, component, landing_page]
.\N02_marketing\P12_orchestration\workflow_marketing.md:112:  - Output: landing_page_html_{mission}.md
.\N02_marketing\P12_orchestration\p02_ra_designer.md:8:agent_id: .claude/agents/landing-page-builder.md
.\N02_marketing\P12_orchestration\p02_ra_designer.md:18:tldr: "Design role bound to landing-page-builder; consumes copy pack, emits visual assets spec."
.\N02_marketing\P12_orchestration\p02_ra_designer.md:30:`designer` -- bound to `.claude/agents/landing-page-builder.md`. Owns the visual assets phase of the launch crew.
.\N02_marketing\P09_config\brand_override_config.md:68:  landing_pages:
.\N02_marketing\P05_output\social_publisher_cex_launch.md:98:F1 CONSTRAIN: kind=landing_page, pillar=P05, schema loaded
.\N02_marketing\P05_output\social_publisher_cex_launch.md:99:F2 BECOME: landing-page-builder loaded (12 ISOs), Creative Lust lens injected
.\N02_marketing\P10_memory\copy_optimization_insights.md:199:landing_page_insights:
.\N02_marketing\P10_memory\copy_optimization_insights.md:303:  long_form_landing_pages:
.\N02_marketing\P09_config\ab_testing_framework.md:14:test_types: [headline, cta, email_subject, landing_page, ad_copy]
.\N02_marketing\P09_config\ab_testing_framework.md:88:  landing_page_tests:
.\N02_marketing\P09_config\ab_testing_framework.md:162:landing_page_testing:
.\N02_marketing\P09_config\ab_testing_framework.md:216:  landing_page_tests:
.\N02_marketing\P10_memory\campaign_performance_memory.md:22:  - landing_page_template
.\N02_marketing\P10_memory\campaign_performance_memory.md:33:channel: "email | social | ads | landing_page"
.\N02_marketing\P10_memory\campaign_performance_memory.md:301:| [[landing_page_template]] | upstream | 0.24 |
.\N02_marketing\P12_orchestration\cross_nucleus_handoffs.md:81:    landing_pages: "messaging_adaptation"
.\N02_marketing\P12_orchestration\cross_nucleus_handoffs.md:186:  copy_type: "pricing_page | sales_email | offer_landing_page | upsell_sequence"
.\N02_marketing\P12_orchestration\cross_nucleus_handoffs.md:252:    landing_pages:
.\N02_marketing\P05_output\self_audit_newpc.md:108:| `kc_landing_page.md` | landing_page | YES -- core output |
.\N03_engineering\P03_prompt\ch_brief_to_multiformat.md:44:2. **Prompt**: Extract and normalize: topic (string), audience (string), requested_formats (list from: course, video, ebook, presentation, podcast, social, landing_page), tone (enum: technical, casual, inspirational, formal), constraints (max duration, word count limits). If any field is missing, infer from context and flag as inferred. Validate topic is specific enough for content production (reject "something about tech"). Output as structured YAML.
.\N03_engineering\P03_prompt\ch_brief_to_multiformat.md:73:1. **Input**: Master longform draft + content plan (ebook, presentation, landing_page sections) + constraint specs
.\N03_engineering\P03_prompt\ch_brief_to_multiformat.md:75:3. **Output**: Long format bundle (ebook_chapters[], slides[], landing_page{})
.\N02_marketing\P08_architecture\component_map_n02.md:84:archetypes/builders/landing-page-builder/ <- full conversion page engine (12 ISOs)
.\N02_marketing\P08_architecture\component_map_n02.md:102:  |-- landing_page_template.md          <- conversion page template
.\N02_marketing\P08_architecture\component_map_n02.md:106:  landing_page, press_release, pitch_deck, case_study, product_tour,
.\N02_marketing\P08_architecture\component_map_n02.md:147:.cex/kinds_meta.json -> resolve kind (tagline? landing_page? social_publisher?)
.\N02_marketing\P05_output\report_intent_resolution_value_prop.md:34:Here's how: when you type "make me a landing page," CEX does not forward those 5 words to an LLM. CEX *compiles* them. It resolves the intent to a kind (`landing_page`), a pillar (`P05_output`), a builder (13 specialized components), loads your brand voice, injects 10+ knowledge sources, applies a quality gate, and wraps everything in a governed envelope. Your 5 words become 1,200+ tokens of structured, validated, brand-aligned context.
.\N02_marketing\P05_output\report_intent_resolution_value_prop.md:66:| 1 | "make me a landing page" | kind=`landing_page`, pillar=P05, builder=landing-page-builder (12 ISOs), brand voice injected, 14 context sources, Tailwind + responsive + dark mode | Production-ready HTML: responsive, accessible (WCAG AA), SEO-tagged, Lighthouse 90+, dark mode, brand-aligned CTA |
.\N02_marketing\P05_output\report_intent_resolution_value_prop.md:111:| design | desenhar, projetar | kind=diagram or landing_page or component_map |
.\N02_marketing\P05_output\report_intent_resolution_value_prop.md:141:| landing | landing, pagina | kind=landing_page, DUAL mode (visual + copy) |
.\N02_marketing\P05_output\product_tour_cex.md:112:**Demo:** Show kinds_meta.json. Filter by `pillar: P05`. 23 output types appear. Click one: `landing_page`. The builder loads. The 12 ISOs are visible. Each has a purpose. This is depth, not breadth.
.\N02_marketing\P05_output\output_visual_report.md:18:  - ex_landing_page_admin_dashboard
.\N02_marketing\P05_output\output_visual_report.md:19:  - landing_page_pet-shop-crm
.\N02_marketing\P05_output\output_visual_report.md:20:  - p09_lpt_landing_page_template
.\N02_marketing\P05_output\output_visual_report.md:226:| [[ex_landing_page_admin_dashboard]] | related | 0.54 |
.\N02_marketing\P05_output\output_visual_report.md:227:| [[landing_page_pet-shop-crm]] | related | 0.50 |
.\N02_marketing\P05_output\output_visual_report.md:228:| [[p09_lpt_landing_page_template]] | sibling | 0.49 |
.\N02_marketing\P05_output\landing_page_template.md:2:id: p09_lpt_landing_page_template
.\N02_marketing\P05_output\landing_page_template.md:10:template_type: landing_page
.\N02_marketing\P05_output\landing_page_template.md:20:tags: [output_template, landing_page, dual_mode, html, tailwind, copy_integration, N02]
.\N02_marketing\P05_output\landing_page_template.md:29:  - landing_page_pet-shop-crm
.\N02_marketing\P05_output\landing_page_template.md:44:component: landing_page_conversion
.\N02_marketing\P05_output\landing_page_template.md:49:page_type: landing_page
.\N02_marketing\P05_output\landing_page_template.md:538:lighthouse landing_page.html --only=performance,accessibility
.\N02_marketing\P05_output\landing_page_template.md:539:w3c-validator landing_page.html
.\N02_marketing\P05_output\landing_page_template.md:540:contrast-checker landing_page.html
.\N02_marketing\P05_output\landing_page_template.md:558:| [[landing_page_pet-shop-crm]] | upstream | 0.53 |
.\N02_marketing\P05_output\output_style_guide.md:20:  - p09_lpt_landing_page_template
.\N02_marketing\P05_output\output_style_guide.md:21:  - landing_page_pet-shop-crm
.\N02_marketing\P05_output\output_style_guide.md:231:| [[p09_lpt_landing_page_template]] | sibling | 0.53 |
.\N02_marketing\P05_output\output_style_guide.md:232:| [[landing_page_pet-shop-crm]] | related | 0.50 |
.\N02_marketing\P05_output\component_template.md:25:  - p09_lpt_landing_page_template
.\N02_marketing\P05_output\component_template.md:29:  - landing_page_petshop_crm
.\N02_marketing\P05_output\component_template.md:387:| [[p09_lpt_landing_page_template]] | sibling | 0.66 |
.\N02_marketing\P05_output\component_template.md:391:| [[landing_page_petshop_crm]] | upstream | 0.47 |
.\N03_engineering\P05_output\ex_landing_page_admin_dashboard.md:2:id: ex_landing_page_admin_dashboard
.\N03_engineering\P05_output\ex_landing_page_admin_dashboard.md:3:kind: landing_page
.\N03_engineering\P05_output\ex_landing_page_admin_dashboard.md:10:author: landing-page-builder
.\N03_engineering\P05_output\ex_landing_page_admin_dashboard.md:34:  - p09_lpt_landing_page_template
.\N03_engineering\P05_output\ex_landing_page_admin_dashboard.md:35:  - landing_page_pet-shop-crm
.\N03_engineering\P05_output\ex_landing_page_admin_dashboard.md:37:  - landing_page_petshop_crm
.\N03_engineering\P05_output\ex_landing_page_admin_dashboard.md:450:| [[p09_lpt_landing_page_template]] | downstream | 0.51 |
.\N03_engineering\P05_output\ex_landing_page_admin_dashboard.md:451:| [[landing_page_pet-shop-crm]] | sibling | 0.50 |
.\N03_engineering\P05_output\ex_landing_page_admin_dashboard.md:453:| [[landing_page_petshop_crm]] | sibling | 0.47 |
.\N03_engineering\P05_output\audit_intent_resolution.md:129:| landing_page | P05 | -- |
.\N02_marketing\P05_output\output_sdk_validation_self_audit.md:61:**Gap identified**: No dedicated `tagline-builder`, `landing-page-builder`, or `email-sequence-builder` exist as standalone builders. These domains are served by prompt-template-builder + action-prompt-builder generically.
.\N02_marketing\P05_output\output_sdk_validation_self_audit.md:101:| landing_page_template.md | "Landing Page Template — Production Ready" | 9.0 | [output_template, landing_page, ...] | None |
.\N02_marketing\P05_output\output_sdk_validation_self_audit.md:148:4. **Consider dedicated builders**: tagline-builder, landing-page-builder would improve kind-resolution for marketing intents
.\N02_marketing\P05_output\case_studies_intent_resolution.md:15:  - landing-page-builder
.\N02_marketing\P05_output\case_studies_intent_resolution.md:52:| F1 CONSTRAIN | Resolved: kind=`landing_page`, pillar=P05, schema loaded. Max 15KB. Naming: `p05_lp_{topic}.html` | 0.1s |
.\N02_marketing\P05_output\case_studies_intent_resolution.md:53:| F2 BECOME | Loaded landing-page-builder (12 ISOs). Activated dual mode: visual (HTML) + copy (persuasion). Lens: Creative Lust -- every element must seduce | 0.3s |
.\N02_marketing\P05_output\case_studies_intent_resolution.md:59:| F8 COLLABORATE | Saved to `N02_marketing/P05_output/landing_page/p05_lp_yoga_studio.html`. Compiled. Committed. Signal sent to N07 | 0.3s |
.\N02_marketing\P05_output\case_studies_intent_resolution.md:278:| [[landing-page-builder]] | downstream | 0.39 |
.\N02_marketing\P04_tools\headline_scorer.md:18:  - landing_page_template
.\N02_marketing\P04_tools\headline_scorer.md:303:| [[landing_page_template]] | downstream | 0.24 |
.\N03_engineering\P05_output\fmt_content_adapter.md:28:  - bld_quality_gate_landing_page
.\N03_engineering\P05_output\fmt_content_adapter.md:220:| [[bld_quality_gate_landing_page]] | downstream | 0.22 |
.\N02_marketing\P07_evals\audit_self_review_n02.md:70:| landing_page | NO | YES | YES (3) | Builder missing -- CRITICAL; landing_page is N02 primary output |
.\N02_marketing\P07_evals\audit_self_review_n02.md:84:**P05 Summary**: 23 kinds -- 3 builders (formatter, parser, and landing_page builder is absent despite being N02's primary output kind). N02 has instances in: landing_page, user_journey, case_study. Critical missing builders: landing_page, pitch_deck, press_release, pricing_page, product_tour, onboarding_flow, interactive_demo.
.\N02_marketing\P07_evals\audit_self_review_n02.md:110:| N03 Engineering | N02 -> N03 | Landing page HTML/CSS needed from N02 copy spec | landing_page (static) -> N03 build | NO -- implicit only |
.\N02_marketing\P07_evals\audit_self_review_n02.md:122:1. **No landing_page builder** (Severity: CRITICAL)
.\N02_marketing\P07_evals\audit_self_review_n02.md:123:   Landing page is N02's single highest-impact output kind. N02 has 3 template instances but no builder with 12 ISOs. Every landing page produced by N02 is unstructured relative to 8F expectations. Without a builder, copy quality cannot be governed by F7. File needed: `archetypes/builders/landing-page-builder/`.
.\N02_marketing\P07_evals\audit_self_review_n02.md:139:1. **Build `landing-page-builder` ISOs** -- 13-ISO builder for `landing_page` kind (P05). N02 already has 3 template instances that can serve as `bld_examples`. Priority: P0. Path: `archetypes/builders/landing-page-builder/`. Dispatch to N03.
.\N02_marketing\P05_output\artifacts_landing_page_template.md:2:id: landing_page_template
.\N02_marketing\P05_output\artifacts_landing_page_template.md:10:domain: landing_pages
.\N02_marketing\P05_output\artifacts_landing_page_template.md:19:  - bld_knowledge_card_landing_page
.\N02_marketing\P05_output\artifacts_landing_page_template.md:20:  - landing-page-builder
.\N02_marketing\P05_output\artifacts_landing_page_template.md:21:  - p01_fse_n02_landing_page
.\N02_marketing\P05_output\artifacts_landing_page_template.md:382:| [[bld_knowledge_card_landing_page]] | upstream | 0.30 |
.\N02_marketing\P05_output\artifacts_landing_page_template.md:383:| [[landing-page-builder]] | related | 0.29 |
.\N02_marketing\P05_output\artifacts_landing_page_template.md:384:| [[p01_fse_n02_landing_page]] | upstream | 0.29 |
.\N02_marketing\P05_output\ad_copy_template.md:17:  - landing_page_template
.\N02_marketing\P05_output\ad_copy_template.md:422:| [[landing_page_template]] | sibling | 0.40 |
.\N02_marketing\P05_output\output_readme_hero.md:50:| **300 Typed Kinds** | Every artifact has a schema. `email_sequence`, `knowledge_card`, `landing_page` — all constrained. |
.\N02_marketing\P04_tools\content_filter_n02.md:123:  landing_page_required: true (for conversion objective)
.\N03_engineering\P07_evals\reasoning_trace_8f_govern.md:13:tldr: "Live F7 GOVERN trace for a landing_page artifact scoring 8.4. Shows 7-gate evaluation, 12LP checklist, retry loop, and the specific fixes that raised the score to 9.1. Teaches both failure and recovery."
.\N03_engineering\P07_evals\reasoning_trace_8f_govern.md:26:**Input artifact:** `landing_page_saas_product.md` (draft from F6)
.\N03_engineering\P07_evals\reasoning_trace_8f_govern.md:45:| H02 | kind `landing_page` exists in kinds_meta.json, pillar=P05 | PASS | Verified via kinds_meta.json |
.\N03_engineering\P07_evals\reasoning_trace_8f_govern.md:61:| 2 | Kind-pillar match | PASS | landing_page -> P05 verified |
.\N03_engineering\P07_evals\reasoning_trace_8f_govern.md:65:| 6 | No invented kinds | PASS | Only landing_page used |
.\N03_engineering\P07_evals\reasoning_trace_8f_govern.md:70:| 11 | CoC naming convention | PASS | landing_page_{domain}.md |
.\N03_engineering\P07_evals\reasoning_trace_8f_govern.md:82:| D2 Semantic | 20% | 8.5 | landing_page concepts well-covered |
.\N03_engineering\P07_evals\reasoning_trace_8f_constrain.md:18:  - n00_landing_page_manifest
.\N03_engineering\P07_evals\reasoning_trace_8f_constrain.md:19:  - bld_memory_landing_page
.\N03_engineering\P07_evals\reasoning_trace_8f_constrain.md:21:  - bld_schema_landing_page
.\N03_engineering\P07_evals\reasoning_trace_8f_constrain.md:22:  - bld_tools_landing_page
.\N03_engineering\P07_evals\reasoning_trace_8f_constrain.md:47:| "landing page" | (direct kind match) | `kind = landing_page` |
.\N03_engineering\P07_evals\reasoning_trace_8f_constrain.md:58:  -> pattern match: "landing page" -> landing_page (kinds_meta.json)
.\N03_engineering\P07_evals\reasoning_trace_8f_constrain.md:62:  -> naming: landing_page_{domain}.md
.\N03_engineering\P07_evals\reasoning_trace_8f_constrain.md:67:- kind: landing_page
.\N03_engineering\P07_evals\reasoning_trace_8f_constrain.md:69:- builder: `archetypes/builders/landing-page-builder/`
.\N03_engineering\P07_evals\reasoning_trace_8f_constrain.md:78:kind: landing_page
.\N03_engineering\P07_evals\reasoning_trace_8f_constrain.md:111:If running autonomously with decision_manifest.yaml: check manifest for `landing_page.target_audience`.
.\N03_engineering\P07_evals\reasoning_trace_8f_constrain.md:120:  kind       : landing_page
.\N03_engineering\P07_evals\reasoning_trace_8f_constrain.md:124:  naming     : landing_page_saas_product.md
.\N03_engineering\P07_evals\reasoning_trace_8f_constrain.md:140:| `kind = pricing_page` | SaaS context without "pricing" keyword -> landing_page first |
.\N03_engineering\P07_evals\reasoning_trace_8f_constrain.md:148:| **Direct match wins** | "landing page" -> `landing_page` without fuzzy search |
.\N03_engineering\P07_evals\reasoning_trace_8f_constrain.md:166:| [[n00_landing_page_manifest]] | upstream | 0.38 |
.\N03_engineering\P07_evals\reasoning_trace_8f_constrain.md:167:| [[bld_memory_landing_page]] | downstream | 0.32 |
.\N03_engineering\P07_evals\reasoning_trace_8f_constrain.md:169:| [[bld_schema_landing_page]] | upstream | 0.29 |
.\N03_engineering\P07_evals\reasoning_trace_8f_constrain.md:170:| [[bld_tools_landing_page]] | upstream | 0.28 |
.\N02_marketing\P05_output\output_dashboard_ui.md:20:  - p09_lpt_landing_page_template
.\N02_marketing\P05_output\output_dashboard_ui.md:21:  - ex_landing_page_admin_dashboard
.\N02_marketing\P05_output\output_dashboard_ui.md:243:| [[p09_lpt_landing_page_template]] | sibling | 0.43 |
.\N02_marketing\P05_output\output_dashboard_ui.md:244:| [[ex_landing_page_admin_dashboard]] | related | 0.39 |
.\N02_marketing\P03_prompt\kc_cex_positioning_statement.md:211:| **Developers** | Every AI project starts from zero. No structure, no reuse, no quality control. | 300 typed artifact kinds with 12-pillar structure. `/build landing_page` produces a complete artifact in seconds. | 305 builders, each with 12 specialized ISOs. Convention over configuration. | "Stop building AI infrastructure. Start expressing intent. CEX has 300 blueprints ready." |
.\N02_marketing\P03_prompt\kc_cex_positioning_statement.md:227:| "300 kinds is too complex for my use case." | Developers touch 3-5 kinds in their first session. The 300-kind taxonomy is the factory floor -- you use the parts you need, like a Rails app uses the models and views it needs. | Lead with: "`/build landing_page` -- one command, one artifact. The 300 kinds work behind the scenes." |
.\N02_marketing\P03_prompt\tpl_outreach_messages.md:138:The practical result: you type "/build landing_page" and CEX produces a complete,
.\N02_marketing\P03_prompt\tpl_outreach_messages.md:172:O resultado pratico: voce digita "/build landing_page" e CEX produz um artefato
.\N02_marketing\P03_prompt\tpl_outreach_messages.md:444:**Quick demo:** `/build landing_page` -> complete, quality-gated artifact
.\N02_marketing\P03_prompt\tpl_outreach_messages.md:624:2. Run: /build landing_page (see the 8F pipeline in action)
.\N03_engineering\P07_evals\quality_gate_intent_resolution.md:49:| E05 | "build a landing page for my product" | landing_page | P05 | N03 | create |
.\N02_marketing\P03_prompt\prompt_template_marketing.md:49:    description: Where copy will appear — facebook_ad | google_ad | email | landing_page | linkedin | instagram
.\N02_marketing\P03_prompt\prompt_template_marketing.md:71:    description: landing_page | hero_section | form | card | button | navigation | dashboard | email_template
.\N02_marketing\P03_prompt\prompt_template_marketing.md:108:keywords: [html, frontend, tailwind, component, responsive, a11y, copy, ad, headline, CTA, funnel, formula, AIDA, PAS, landing_page]
.\N02_marketing\P03_prompt\prompt_template_marketing.md:144:| channel | string | YES* | — | facebook_ad / email / landing_page / etc. |
.\N02_marketing\P03_prompt\prompt_template_marketing.md:152:| component_type | string | YES* | — | landing_page / hero_section / form / card / button / etc. |
.\N02_marketing\P03_prompt\prompt_template_marketing.md:318:When `{{component_type}}` = landing_page:
.\N02_marketing\P03_prompt\prompt_template_marketing.md:468:component_type: "landing_page"
.\N02_marketing\P03_prompt\prompt_template_marketing.md:480:page: landing_page_PAS
.\N02_marketing\P01_knowledge\kc_campaign.md:334:| `landing_page_template.md` | LP structure mirrors funnel stage (TOFU/MOFU/BOFU) |
.\N02_marketing\P06_schema\html_output_schema.md:23:  - bld_quality_gate_landing_page
.\N02_marketing\P06_schema\html_output_schema.md:46:page_type: string # landing_page | component | email | form (optional)
.\N02_marketing\P06_schema\html_output_schema.md:191:component: landing_page_hero
.\N02_marketing\P06_schema\html_output_schema.md:196:page_type: landing_page
.\N02_marketing\P06_schema\html_output_schema.md:309:| [[bld_quality_gate_landing_page]] | upstream | 0.40 |
.\N03_engineering\P07_evals\kind_gap_audit_m1.md:106:| P05_output/ex_landing_page_admin_dashboard.md | landing_page | P05 | MISSING |
.\N02_marketing\P01_knowledge\p01_fse_n02_landing_page.md:2:id: p01_fse_n02_landing_page
.\N02_marketing\P01_knowledge\p01_fse_n02_landing_page.md:23:  - landing_page_template
.\N02_marketing\P01_knowledge\p01_fse_n02_landing_page.md:26:  - landing-page-builder
.\N02_marketing\P01_knowledge\p01_fse_n02_landing_page.md:31:F3 INJECT: kc_campaign + input_schema_campaign_brief + landing_page_template + quality_gate_marketing. Match: 80%
.\N02_marketing\P01_knowledge\p01_fse_n02_landing_page.md:55:task: write_landing_page_copy
.\N02_marketing\P01_knowledge\p01_fse_n02_landing_page.md:70:F1: kind=landing_page/P05, audience=technical, tone=precise_confident
.\N02_marketing\P01_knowledge\p01_fse_n02_landing_page.md:71:F2: N02 + landing-page-builder context. Hero = promise + desire, not description.
.\N02_marketing\P01_knowledge\p01_fse_n02_landing_page.md:124:task: write_landing_page_copy
.\N02_marketing\P01_knowledge\p01_fse_n02_landing_page.md:139:F1: kind=landing_page/P05, audience=D2C_fashion, tone=warm_irreverent
.\N02_marketing\P01_knowledge\p01_fse_n02_landing_page.md:194:task: write_landing_page_copy
.\N02_marketing\P01_knowledge\p01_fse_n02_landing_page.md:216:F1: kind=landing_page/P05, legal_note active, real scarcity present
.\N02_marketing\P01_knowledge\p01_fse_n02_landing_page.md:309:| [[landing_page_template]] | downstream | 0.31 |
.\N02_marketing\P01_knowledge\p01_fse_n02_landing_page.md:312:| [[landing-page-builder]] | downstream | 0.26 |
.\N02_marketing\P06_schema\sch_type_def_n02.md:50:| channel | string | yes | Email, ad, landing_page, social, or nurture |
.\N02_marketing\P06_schema\sch_type_def_n02.md:115:  channel: landing_page
.\N02_marketing\P01_knowledge\kc_tailwind_patterns.md:14:  - landing_page_petshop_crm
.\N02_marketing\P01_knowledge\kc_tailwind_patterns.md:16:  - landing_page_pet-shop-crm
.\N02_marketing\P01_knowledge\kc_tailwind_patterns.md:17:  - p09_lpt_landing_page_template
.\N02_marketing\P01_knowledge\kc_tailwind_patterns.md:70:| [[landing_page_petshop_crm]] | downstream | 0.51 |
.\N02_marketing\P01_knowledge\kc_tailwind_patterns.md:72:| [[landing_page_pet-shop-crm]] | downstream | 0.48 |
.\N02_marketing\P01_knowledge\kc_tailwind_patterns.md:73:| [[p09_lpt_landing_page_template]] | downstream | 0.48 |
.\N02_marketing\P01_knowledge\kc_seeding_playbook.md:42:| "15-minute first demo" path | CrewAI | `/build landing_page` produces artifact in under 5 minutes |
.\N02_marketing\P01_knowledge\kc_seeding_playbook.md:150:| Demo GIF showing `/build landing_page` (30 seconds) | REQUIRED | Record with asciinema or screen capture; show 8F trace |
.\N02_marketing\P01_knowledge\kc_seeding_playbook.md:151:| 3-line Quick Start in README | REQUIRED | `pip install cex` -> `cex init` -> `cex build landing_page` |
.\N02_marketing\P01_knowledge\kc_seeding_playbook.md:249:You say: "build landing_page"
.\N02_marketing\P01_knowledge\kc_seeding_playbook.md:309:1. **300 typed artifact kinds**: Every output has a kind (knowledge_card, landing_page,
.\N02_marketing\P01_knowledge\kc_seeding_playbook.md:325:/build landing_page
.\N02_marketing\P01_knowledge\kc_seeding_playbook.md:398:- /build landing_page walkthrough
.\N02_marketing\P01_knowledge\kc_seeding_playbook.md:427:- 300 artifact kinds (from knowledge_card to landing_page to workflow)
.\N02_marketing\P01_knowledge\kno_chunk_strategy_n02.md:142:  channel: landing_page
.\N02_marketing\P01_knowledge\p01_fse_n02_ad_copy.md:25:  - p01_fse_n02_landing_page
.\N02_marketing\P01_knowledge\p01_fse_n02_ad_copy.md:319:| [[p01_fse_n02_landing_page]] | sibling | 0.31 |

codex
The local landing-page sample is enough to anchor format, but I’m checking the builder schema and prompt for any strict field or section requirements before I finalize the artifact text.
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'Get-Content -Raw archetypes/builders/landing-page-builder/bld_architecture_landing_page.md' in C:\Users\CEX\Documents\GitHub\cex
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'Get-Content -Raw archetypes/builders/landing-page-builder/bld_prompt_landing_page.md' in C:\Users\CEX\Documents\GitHub\cex
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'Get-Content -Raw archetypes/builders/landing-page-builder/bld_schema_landing_page.md' in C:\Users\CEX\Documents\GitHub\cex
2026-04-29T13:54:48.352116Z ERROR codex_core::tools::router: error=Exit code: 124
Wall time: 10.1 seconds
Output:
command timed out after 10130 milliseconds

2026-04-29T13:54:48.352661Z ERROR codex_core::tools::router: error=Exit code: 124
Wall time: 10.1 seconds
Output:
command timed out after 10129 milliseconds

 exited 124 in 10130ms:
 exited 124 in 10129ms:
 exited 124 in 10142ms:
2026-04-29T13:54:48.353297Z ERROR codex_core::tools::router: error=Exit code: 124
Wall time: 10.1 seconds
Output:
command timed out after 10142 milliseconds

codex
Those builder docs are large. I’m switching to targeted extracts for the specific landing page constraints instead of loading the full files.
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'rg -n "12 sections|Open Graph|JSON-LD|Tailwind|dark mode|section order|aria-label|CTA|responsive" archetypes/builders/landing-page-builder/bld_schema_landing_page.md' in C:\Users\CEX\Documents\GitHub\cex
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'rg -n "12 sections|Open Graph|JSON-LD|Tailwind|dark mode|section order|aria-label|CTA|responsive" archetypes/builders/landing-page-builder/bld_prompt_landing_page.md' in C:\Users\CEX\Documents\GitHub\cex
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'rg -n "12 sections|Open Graph|JSON-LD|Tailwind|dark mode|section order|aria-label|CTA|responsive" archetypes/builders/landing-page-builder/bld_architecture_landing_page.md' in C:\Users\CEX\Documents\GitHub\cex
 succeeded in 1745ms:
41:responsive: true
52:  og_image: string       # Open Graph image URL
66:    responsive: boolean

 succeeded in 2574ms:
31:BRIEF → STRUCTURE → DESIGN_TOKENS → BUILD(12 sections) → ASSEMBLE → OPTIMIZE(SEO+A11y+Perf) → VALIDATE
37:<section id="{name}" aria-label="{label}" class="py-16 md:py-24 {bg}">
46:HTML + Tailwind CDN (default)
48:├── Tailwind via CDN <script> (no build step)
53:React + Tailwind (optional)
73:2. social-publisher-builder → Open Graph meta for social sharing

 succeeded in 3680ms:
30:2. **STRUCTURE** — Choose section order based on goal:
31:   - SaaS product: HERO > FEATURES > SOCIAL-PROOF > PRICING > FAQ > CTA
32:   - Service/Agency: HERO > PROBLEM > SOLUTION > HOW-IT-WORKS > TESTIMONIALS > CTA
33:   - Course/Infoproduct: HERO > PROBLEM > TRANSFORMATION > MODULES > PRICING > FAQ > CTA > GUARANTEE
41:   - Each section has: id, aria-label, responsive classes, CTA or interaction
42:   - Use Tailwind utility classes (no costm CSS unless unavoidable)
45:   - DOCTYPE, html lang, head (meta, fonts, Tailwind CDN), body
49:   - Open Graph meta tags (title, description, image, url)
50:   - JSON-LD structured data (Organization or Product)
51:   - GTM/GA4 data attributes on CTAs
55:   - All 12 sections present (or justified omission)
56:   - Mobile responsive (no horizontal scroll)
57:   - All CTAs have href or onclick
64:| HTML + Tailwind CDN | Default, zero build | Single .html file |
65:| React + Tailwind | User has React project | .tsx component |

codex
---
id: p05_lp_cexai_stress_test
kind: landing_page
pillar: P05
title: "CEXAI Stress Test Landing Page"
version: "1.0.0"
quality: null
tags:
  - landing_page
  - cexai
  - stress_test
  - tailwind
  - html
  - conversion
  - P05
tldr: "Production-ready mobile-first landing page for CEXAI, positioned as a typed knowledge system for LLM agents, with full-funnel SaaS sections, SEO metadata, GTM-ready CTAs, and dark mode."
density_score: 0.86
domain: "CEXAI stress test"
related:
  - "[[landing-page-builder]]"
  - "[[kc_landing_page]]"
  - "[[n00_landing_page_manifest]]"
  - "[[bld_instruction_landing_page]]"
  - "[[bld_quality_gate_landing_page]]"
  - "[[bld_schema_landing_page]]"
  - "[[bld_architecture_landing_page]]"
  - "[[bld_knowledge_card_landing_page]]"
  - "[[spec_n02_part2]]"
  - "[[bld_tools_landing_page]]"
---

```html
<!DOCTYPE html>
<html lang="en" class="scroll-smooth dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>CEXAI | Typed Knowledge Infrastructure for LLM Agents</title>
  <meta name="description" content="CEXAI is Cognitive Exchange AI: a typed knowledge system for LLM agents that turns conversations into governed, searchable, reusable assets." />
  <meta name="keywords" content="CEXAI, Cognitive Exchange AI, LLM agents, typed knowledge system, AI infrastructure, prompt engineering, agent memory" />
  <meta name="theme-color" content="#0f172a" />
  <meta property="og:title" content="CEXAI | Typed Knowledge Infrastructure for LLM Agents" />
  <meta property="og:description" content="Stop rebuilding context. CEXAI turns every conversation into typed, governed, reusable knowledge assets." />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="https://cexai.dev/stress-test" />
  <meta property="og:image" content="https://cexai.dev/og/cexai-stress-test.png" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="CEXAI | Typed Knowledge Infrastructure for LLM Agents" />
  <meta name="twitter:description" content="Typed knowledge, governed artifacts, and persistent memory for serious LLM workflows." />
  <meta name="twitter:image" content="https://cexai.dev/og/cexai-stress-test.png" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet" />
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {
      darkMode: 'class',
      theme: {
        extend: {
          fontFamily: {
            display: ['Space Grotesk', 'sans-serif'],
            mono: ['IBM Plex Mono', 'monospace']
          },
          colors: {
            ink: '#08111f',
            steel: '#0f172a',
            mist: '#e2e8f0',
            ember: '#f97316',
            sand: '#f4c87a',
            tide: '#22d3ee'
          },
          boxShadow: {
            flare: '0 20px 60px rgba(249,115,22,0.20)'
          }
        }
      }
    };
  </script>
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "SoftwareApplication",
    "name": "CEXAI",
    "alternateName": "Cognitive Exchange AI",
    "applicationCategory": "DeveloperApplication",
    "description": "Typed knowledge system for LLM agents that compiles conversations into governed, searchable artifacts.",
    "url": "https://cexai.dev/stress-test",
    "offers": {
      "@type": "Offer",
      "price": "0",
      "priceCurrency": "USD"
    }
  }
  </script>
</head>
<body class="bg-stone-50 text-slate-900 antialiased dark:bg-steel dark:text-slate-100">
  <div class="fixed inset-x-0 top-0 z-50 border-b border-slate-200/70 bg-stone-50/90 backdrop-blur dark:border-slate-800 dark:bg-steel/85">
    <div class="mx-auto flex max-w-7xl items-center justify-between px-4 py-4 sm:px-6 lg:px-8">
      <a href="#hero" class="font-display text-lg font-bold tracking-tight">CEXAI</a>
      <nav aria-label="Primary" class="hidden items-center gap-6 text-sm md:flex">
        <a href="#features" class="hover:text-ember">Features</a>
        <a href="#workflow" class="hover:text-ember">Workflow</a>
        <a href="#pricing" class="hover:text-ember">Pricing</a>
        <a href="#faq" class="hover:text-ember">FAQ</a>
      </nav>
      <a href="#cta-final" class="rounded-full bg-slate-900 px-4 py-2 text-sm font-semibold text-white transition hover:bg-ember dark:bg-ember dark:text-slate-950"
         data-gtm-event="cta_click" data-gtm-section="header" data-gtm-label="book-demo">
        Book a Demo
      </a>
    </div>
  </div>

  <main class="overflow-x-hidden">
    <section id="hero" aria-label="Hero" class="relative pt-28 sm:pt-32">
      <div class="absolute inset-0 bg-[radial-gradient(circle_at_top_left,_rgba(34,211,238,0.18),_transparent_35%),radial-gradient(circle_at_80%_20%,_rgba(249,115,22,0.18),_transparent_30%),linear-gradient(180deg,_#fffaf2_0%,_#f8fafc_65%,_#ffffff_100%)] dark:bg-[radial-gradient(circle_at_top_left,_rgba(34,211,238,0.12),_transparent_35%),radial-gradient(circle_at_80%_20%,_rgba(249,115,22,0.18),_transparent_30%),linear-gradient(180deg,_#08111f_0%,_#0f172a_70%,_#08111f_100%)]"></div>
      <div class="relative mx-auto grid max-w-7xl gap-14 px-4 pb-16 sm:px-6 lg:grid-cols-2 lg:px-8 lg:pb-24">
        <div class="self-center">
          <p class="font-mono text-xs uppercase tracking-[0.24em] text-ember">Cognitive Exchange AI</p>
          <h1 class="mt-4 max-w-xl font-display text-4xl font-bold leading-tight sm:text-5xl lg:text-6xl">
            Turn fragile agent chats into typed knowledge that compounds.
          </h1>
          <p class="mt-6 max-w-xl text-lg leading-8 text-slate-600 dark:text-slate-300">
            CEXAI is a typed knowledge system for LLM agents. It captures decisions, artifacts, and workflows in structured files your team can search, govern, and reuse.
          </p>
          <div class="mt-8 flex flex-col gap-3 sm:flex-row">
            <a href="#cta-final"
               class="rounded-full bg-ember px-6 py-3 text-center font-semibold text-slate-950 shadow-flare transition hover:bg-orange-400"
               data-gtm-event="cta_click" data-gtm-section="hero" data-gtm-label="start-stress-test">
              Start the Stress Test
            </a>
            <a href="#workflow"
               class="rounded-full border border-slate-300 px-6 py-3 text-center font-semibold transition hover:border-ember hover:text-ember dark:border-slate-700"
               data-gtm-event="cta_click" data-gtm-section="hero" data-gtm-label="see-workflow">
              See the 8F Flow
            </a>
          </div>
          <div class="mt-8 flex flex-wrap gap-3 text-sm text-slate-600 dark:text-slate-300">
            <span class="rounded-full bg-white/80 px-3 py-1 dark:bg-slate-900/80">300 typed kinds</span>
            <span class="rounded-full bg-white/80 px-3 py-1 dark:bg-slate-900/80">12 pillars</span>
            <span class="rounded-full bg-white/80 px-3 py-1 dark:bg-slate-900/80">Multi-runtime</span>
          </div>
        </div>
        <div class="relative">
          <div class="rounded-[2rem] border border-slate-200 bg-white p-5 shadow-2xl dark:border-slate-800 dark:bg-slate-950">
            <div class="flex items-center justify-between border-b border-slate-200 pb-4 dark:border-slate-800">
              <div>
                <p class="font-mono text-xs uppercase tracking-[0.24em] text-tide">Live Artifact Trace</p>
                <p class="mt-1 font-display text-xl font-bold">`landing_page` build</p>
              </div>
              <span class="rounded-full bg-emerald-100 px-3 py-1 text-xs font-semibold text-emerald-700 dark:bg-emerald-950 dark:text-emerald-300">quality: null</span>
            </div>
            <div class="mt-4 space-y-3 font-mono text-sm text-slate-700 dark:text-slate-300">
              <div class="rounded-2xl bg-stone-50 p-3 dark:bg-slate-900">F1 CONSTRAIN → kind: `landing_page`, pillar: `P05`, nucleus: `N03`</div>
              <div class="rounded-2xl bg-stone-50 p-3 dark:bg-slate-900">F3 INJECT → builder ISOs + schema + knowledge cards</div>
              <div class="rounded-2xl bg-stone-50 p-3 dark:bg-slate-900">F6 PRODUCE → full HTML with SEO, Tailwind, CTA instrumentation</div>
              <div class="rounded-2xl bg-stone-50 p-3 dark:bg-slate-900">F7 GOVERN → checks for structure, responsiveness, density, gates</div>
            </div>
            <a href="#architecture"
               class="mt-5 inline-flex rounded-full border border-slate-300 px-4 py-2 text-sm font-semibold transition hover:border-ember hover:text-ember dark:border-slate-700"
               data-gtm-event="cta_click" data-gtm-section="hero-card" data-gtm-label="view-architecture">
              View the system anatomy
            </a>
          </div>
        </div>
      </div>
    </section>

    <section id="logos" aria-label="Trust signals" class="border-y border-slate-200 bg-white/80 py-6 dark:border-slate-800 dark:bg-slate-950/70">
      <div class="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div class="flex flex-col items-start justify-between gap-4 md:flex-row md:items-center">
          <p class="font-mono text-xs uppercase tracking-[0.24em] text-slate-500">Built for teams tired of stateless AI</p>
          <div class="grid w-full grid-cols-2 gap-3 text-sm font-semibold sm:grid-cols-4 md:w-auto">
            <span class="rounded-full border border-slate-200 px-4 py-2 text-center dark:border-slate-800">Git-native</span>
            <span class="rounded-full border border-slate-200 px-4 py-2 text-center dark:border-slate-800">Schema-first</span>
            <span class="rounded-full border border-slate-200 px-4 py-2 text-center dark:border-slate-800">Model-agnostic</span>
            <span class="rounded-full border border-slate-200 px-4 py-2 text-center dark:border-slate-800">Audit-ready</span>
          </div>
        </div>
        <div class="mt-4">
          <a href="#proof" class="text-sm font-semibold text-ember"
             data-gtm-event="cta_click" data-gtm-section="logos" data-gtm-label="jump-to-proof">
            See why teams switch from prompt chaos
          </a>
        </div>
      </div>
    </section>

    <section id="problem" aria-label="Problem" class="py-16 sm:py-20">
      <div class="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div class="max-w-2xl">
          <p class="font-mono text-xs uppercase tracking-[0.24em] text-ember">The break point</p>
          <h2 class="mt-3 font-display text-3xl font-bold sm:text-4xl">Raw LLM output does not become organizational memory on its own.</h2>
          <p class="mt-4 text-lg text-slate-600 dark:text-slate-300">
            Your best prompts, fixes, and decisions stay trapped inside chat logs. New sessions restart from zero. New teammates inherit none of the reasoning.
          </p>
        </div>
        <div class="mt-10 grid gap-6 md:grid-cols-3">
          <article class="rounded-3xl border border-slate-200 bg-white p-6 dark:border-slate-800 dark:bg-slate-950">
            <h3 class="font-display text-xl font-bold">Context resets</h3>
            <p class="mt-3 text-slate-600 dark:text-slate-300">Every serious task begins by re-explaining the repo, the architecture, the decisions, and the constraints.</p>
            <a href="#solution" class="mt-4 inline-block text-sm font-semibold text-ember"
               data-gtm-event="cta_click" data-gtm-section="problem" data-gtm-label="fix-context-resets">
              Show the fix
            </a>
          </article>
          <article class="rounded-3xl border border-slate-200 bg-white p-6 dark:border-slate-800 dark:bg-slate-950">
            <h3 class="font-display text-xl font-bold">No typed outputs</h3>
            <p class="mt-3 text-slate-600 dark:text-slate-300">Without schemas, agents improvise structure. That makes output harder to search, govern, validate, and reuse.</p>
            <a href="#features" class="mt-4 inline-block text-sm font-semibold text-ember"
               data-gtm-event="cta_click" data-gtm-section="problem" data-gtm-label="see-typed-features">
              Explore typed artifacts
            </a>
          </article>
          <article class="rounded-3xl border border-slate-200 bg-white p-6 dark:border-slate-800 dark:bg-slate-950">
            <h3 class="font-display text-xl font-bold">Memory without control</h3>
            <p class="mt-3 text-slate-600 dark:text-slate-300">Most memory layers are blobs. They remember text, not governed assets, quality gates, or stable artifact kinds.</p>
            <a href="#architecture" class="mt-4 inline-block text-sm font-semibold text-ember"
               data-gtm-event="cta_click" data-gtm-section="problem" data-gtm-label="view-memory-architecture">
              Inspect the architecture
            </a>
          </article>
        </div>
      </div>
    </section>

    <section id="solution" aria-label="Solution" class="bg-slate-900 py-16 text-white sm:py-20 dark:bg-ink">
      <div class="mx-auto grid max-w-7xl gap-10 px-4 sm:px-6 lg:grid-cols-[1.1fr_0.9fr] lg:px-8">
        <div>
          <p class="font-mono text-xs uppercase tracking-[0.24em] text-sand">The system shift</p>
          <h2 class="mt-3 font-display text-3xl font-bold sm:text-4xl">CEXAI compiles conversations into typed, governed knowledge assets.</h2>
          <p class="mt-4 max-w-2xl text-lg text-slate-300">
            Instead of storing vague chat summaries, CEXAI produces files with known kinds, frontmatter, structure, lineage, and validation expectations. The result is memory you can operate on.
          </p>
          <div class="mt-8 flex flex-col gap-3 sm:flex-row">
            <a href="#pricing" class="rounded-full bg-sand px-6 py-3 text-center font-semibold text-slate-950 transition hover:bg-amber-300"
               data-gtm-event="cta_click" data-gtm-section="solution" data-gtm-label="see-pricing">
              Compare plans
            </a>
            <a href="#faq" class="rounded-full border border-slate-600 px-6 py-3 text-center font-semibold transition hover:border-sand hover:text-sand"
               data-gtm-event="cta_click" data-gtm-section="solution" data-gtm-label="read-faq">
              Read the FAQ
            </a>
          </div>
        </div>
        <div class="rounded-[2rem] border border-white/10 bg-white/5 p-6">
          <ul class="space-y-4 text-sm">
            <li class="rounded-2xl bg-white/5 p-4">`knowledge_card` for reusable expertise</li>
            <li class="rounded-2xl bg-white/5 p-4">`landing_page` for production-ready HTML output</li>
            <li class="rounded-2xl bg-white/5 p-4">`quality_gate` for governed review criteria</li>
            <li class="rounded-2xl bg-white/5 p-4">`workflow` for repeatable operational logic</li>
          </ul>
          <a href="#workflow" class="mt-5 inline-block text-sm font-semibold text-sand"
             data-gtm-event="cta_click" data-gtm-section="solution-card" data-gtm-label="follow-8f">
            Follow the 8F pipeline
          </a>
        </div>
      </div>
    </section>

    <section id="features" aria-label="Features" class="py-16 sm:py-20">
      <div class="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div class="flex flex-col gap-4 md:flex-row md:items-end md:justify-between">
          <div class="max-w-2xl">
            <p class="font-mono text-xs uppercase tracking-[0.24em] text-ember">Core capabilities</p>
            <h2 class="mt-3 font-display text-3xl font-bold sm:text-4xl">Infrastructure for people who need more than clever prompts.</h2>
          </div>
          <a href="#cta-final" class="text-sm font-semibold text-ember"
             data-gtm-event="cta_click" data-gtm-section="features" data-gtm-label="claim-walkthrough">
            Claim a walkthrough
          </a>
        </div>
        <div class="mt-10 grid gap-6 md:grid-cols-2 xl:grid-cols-4">
          <article class="rounded-3xl border border-slate-200 bg-white p-6 dark:border-slate-800 dark:bg-slate-950">
            <h3 class="font-display text-xl font-bold">300 typed kinds</h3>
            <p class="mt-3 text-slate-600 dark:text-slate-300">Every output has a canonical home, not an improvised format.</p>
          </article>
          <article class="rounded-3xl border border-slate-200 bg-white p-6 dark:border-slate-800 dark:bg-slate-950">
            <h3 class="font-display text-xl font-bold">12-pillar architecture</h3>
            <p class="mt-3 text-slate-600 dark:text-slate-300">Knowledge, prompts, tools, output, memory, governance, and orchestration stay separated.</p>
          </article>
          <article class="rounded-3xl border border-slate-200 bg-white p-6 dark:border-slate-800 dark:bg-slate-950">
            <h3 class="font-display text-xl font-bold">Multi-runtime sovereignty</h3>
            <p class="mt-3 text-slate-600 dark:text-slate-300">Run on GPT, Claude, Gemini, or Ollama without surrendering your repo.</p>
          </article>
          <article class="rounded-3xl border border-slate-200 bg-white p-6 dark:border-slate-800 dark:bg-slate-950">
            <h3 class="font-display text-xl font-bold">Governed outputs</h3>
            <p class="mt-3 text-slate-600 dark:text-slate-300">Frontmatter, quality gates, and file-level traceability make artifacts reviewable.</p>
          </article>
        </div>
      </div>
    </section>

    <section id="architecture" aria-label="Architecture" class="bg-stone-100 py-16 dark:bg-slate-900 sm:py-20">
      <div class="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div class="grid gap-10 lg:grid-cols-2">
          <div>
            <p class="font-mono text-xs uppercase tracking-[0.24em] text-ember">System anatomy</p>
            <h2 class="mt-3 font-display text-3xl font-bold sm:text-4xl">Knowledge is only useful when the system can route, validate, and rehydrate it.</h2>
            <p class="mt-4 text-lg text-slate-600 dark:text-slate-300">
              CEXAI treats artifacts as operational units. That means builders, schemas, and governance are first-class, not afterthoughts.
            </p>
            <a href="#proof" class="mt-6 inline-block rounded-full border border-slate-300 px-5 py-3 font-semibold transition hover:border-ember hover:text-ember dark:border-slate-700"
               data-gtm-event="cta_click" data-gtm-section="architecture" data-gtm-label="see-results">
              See the operating impact
            </a>
          </div>
          <div class="grid gap-4">
            <div class="rounded-3xl bg-white p-5 dark:bg-slate-950">
              <p class="font-mono text-xs uppercase tracking-[0.24em] text-tide">Nuclei</p>
              <p class="mt-2 text-slate-600 dark:text-slate-300">Specialist execution units keep roles explicit across intelligence, engineering, operations, and orchestration.</p>
            </div>
            <div class="rounded-3xl bg-white p-5 dark:bg-slate-950">
              <p class="font-mono text-xs uppercase tracking-[0.24em] text-tide">Builder ISOs</p>
              <p class="mt-2 text-slate-600 dark:text-slate-300">Each artifact kind pulls structured instructions instead of relying on one giant prompt.</p>
            </div>
            <div class="rounded-3xl bg-white p-5 dark:bg-slate-950">
              <p class="font-mono text-xs uppercase tracking-[0.24em] text-tide">Git-backed memory</p>
              <p class="mt-2 text-slate-600 dark:text-slate-300">Your history lives in inspectable files, with versions, diffs, and explicit lineage.</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section id="workflow" aria-label="Workflow" class="py-16 sm:py-20">
      <div class="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div class="max-w-2xl">
          <p class="font-mono text-xs uppercase tracking-[0.24em] text-ember">8F workflow</p>
          <h2 class="mt-3 font-display text-3xl font-bold sm:text-4xl">From raw intent to governed artifact in eight functions.</h2>
        </div>
        <div class="mt-10 grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
          <div class="rounded-3xl border border-slate-200 p-5 dark:border-slate-800">
            <p class="font-mono text-xs text-slate-500">F1-F2</p>
            <h3 class="mt-2 font-display text-xl font-bold">Constrain + Become</h3>
            <p class="mt-3 text-slate-600 dark:text-slate-300">Resolve intent, load the correct builder identity, and establish the target artifact contract.</p>
          </div>
          <div class="rounded-3xl border border-slate-200 p-5 dark:border-slate-800">
            <p class="font-mono text-xs text-slate-500">F3-F4</p>
            <h3 class="mt-2 font-display text-xl font-bold">Inject + Reason</h3>
            <p class="mt-3 text-slate-600 dark:text-slate-300">Load context sources, extract constraints, and decide the page structure before writing code.</p>
          </div>
          <div class="rounded-3xl border border-slate-200 p-5 dark:border-slate-800">
            <p class="font-mono text-xs text-slate-500">F5-F6</p>
            <h3 class="mt-2 font-display text-xl font-bold">Call + Produce</h3>
            <p class="mt-3 text-slate-600 dark:text-slate-300">Use the right tools and output a complete page, not a fragment or style sketch.</p>
          </div>
          <div class="rounded-3xl border border-slate-200 p-5 dark:border-slate-800">
            <p class="font-mono text-xs text-slate-500">F7-F8</p>
            <h3 class="mt-2 font-display text-xl font-bold">Govern + Collaborate</h3>
            <p class="mt-3 text-slate-600 dark:text-slate-300">Run quality gates, preserve traceability, and publish an artifact other agents can build on.</p>
          </div>
        </div>
        <div class="mt-8">
          <a href="#pricing" class="text-sm font-semibold text-ember"
             data-gtm-event="cta_click" data-gtm-section="workflow" data-gtm-label="price-the-system">
            Price the system
          </a>
        </div>
      </div>
    </section>

    <section id="proof" aria-label="Social proof" class="bg-slate-950 py-16 text-white sm:py-20 dark:bg-black">
      <div class="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div class="grid gap-8 lg:grid-cols-[0.9fr_1.1fr]">
          <div>
            <p class="font-mono text-xs uppercase tracking-[0.24em] text-sand">Why it lands</p>
            <h2 class="mt-3 font-display text-3xl font-bold sm:text-4xl">The value is not “better prompts.” The value is compounding memory with operating discipline.</h2>
            <a href="#faq" class="mt-6 inline-block rounded-full bg-white px-5 py-3 font-semibold text-slate-950 transition hover:bg-sand"
               data-gtm-event="cta_click" data-gtm-section="proof" data-gtm-label="proof-to-faq">
              Answer the hard questions
            </a>
          </div>
          <div class="grid gap-4 sm:grid-cols-3">
            <blockquote class="rounded-3xl bg-white/5 p-5">
              <p class="font-display text-3xl font-bold text-sand">5 min</p>
              <p class="mt-2 text-sm text-slate-300">to go from intent to a structured artifact instead of an ad hoc answer.</p>
            </blockquote>
            <blockquote class="rounded-3xl bg-white/5 p-5">
              <p class="font-display text-3xl font-bold text-sand">300+</p>
              <p class="mt-2 text-sm text-slate-300">typed output patterns, enabling repeatable generation instead of one-off prompting.</p>
            </blockquote>
            <blockquote class="rounded-3xl bg-white/5 p-5">
              <p class="font-display text-3xl font-bold text-sand">1 repo</p>
              <p class="mt-2 text-sm text-slate-300">for system memory, artifact lineage, and operational reuse across agents.</p>
            </blockquote>
          </div>
        </div>
      </div>
    </section>

    <section id="pricing" aria-label="Pricing" class="py-16 sm:py-20">
      <div class="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div class="max-w-2xl">
          <p class="font-mono text-xs uppercase tracking-[0.24em] text-ember">Pricing</p>
          <h2 class="mt-3 font-display text-3xl font-bold sm:text-4xl">Start free. Add guidance when your system complexity rises.</h2>
        </div>
        <div class="mt-10 grid gap-6 lg:grid-cols-3">
          <article class="rounded-[2rem] border border-slate-200 bg-white p-8 dark:border-slate-800 dark:bg-slate-950">
            <h3 class="font-display text-2xl font-bold">Self-Hosted</h3>
            <p class="mt-2 text-slate-600 dark:text-slate-300">For builders who want the repo and the system.</p>
            <p class="mt-6 font-display text-5xl font-bold">$0</p>
            <ul class="mt-6 space-y-3 text-sm text-slate-600 dark:text-slate-300">
              <li>All core architecture</li>
              <li>Typed artifact workflow</li>
              <li>Use your own models</li>
            </ul>
            <a href="#cta-final" class="mt-8 block rounded-full border border-slate-300 px-5 py-3 text-center font-semibold transition hover:border-ember hover:text-ember dark:border-slate-700"
               data-gtm-event="cta_click" data-gtm-section="pricing" data-gtm-label="choose-self-hosted">
              Start Free
            </a>
          </article>
          <article class="rounded-[2rem] border-2 border-ember bg-slate-900 p-8 text-white shadow-flare dark:bg-ink">
            <p class="font-mono text-xs uppercase tracking-[0.24em] text-sand">Most popular</p>
            <h3 class="mt-2 font-display text-2xl font-bold">Operator</h3>
            <p class="mt-2 text-slate-300">For teams implementing typed knowledge at speed.</p>
            <p class="mt-6 font-display text-5xl font-bold">$197</p>
            <ul class="mt-6 space-y-3 text-sm text-slate-300">
              <li>Implementation guidance</li>
              <li>Stress-test templates</li>
              <li>Operating playbooks</li>
            </ul>
            <a href="#cta-final" class="mt-8 block rounded-full bg-sand px-5 py-3 text-center font-semibold text-slate-950 transition hover:bg-amber-300"
               data-gtm-event="cta_click" data-gtm-section="pricing" data-gtm-label="choose-operator">
              Get Operator Access
            </a>
          </article>
          <article class="rounded-[2rem] border border-slate-200 bg-white p-8 dark:border-slate-800 dark:bg-slate-950">
            <h3 class="font-display text-2xl font-bold">Enterprise</h3>
            <p class="mt-2 text-slate-600 dark:text-slate-300">For organizations standardizing agent workflows.</p>
            <p class="mt-6 font-display text-5xl font-bold">Custom</p>
            <ul class="mt-6 space-y-3 text-sm text-slate-600 dark:text-slate-300">
              <li>Custom rollout design</li>
              <li>Private enablement</li>
              <li>Architecture review</li>
            </ul>
            <a href="#cta-final" class="mt-8 block rounded-full border border-slate-300 px-5 py-3 text-center font-semibold transition hover:border-ember hover:text-ember dark:border-slate-700"
               data-gtm-event="cta_click" data-gtm-section="pricing" data-gtm-label="choose-enterprise">
              Talk to Sales
            </a>
          </article>
        </div>
      </div>
    </section>

    <section id="faq" aria-label="Frequently asked questions" class="bg-stone-100 py-16 dark:bg-slate-900 sm:py-20">
      <div class="mx-auto max-w-4xl px-4 sm:px-6 lg:px-8">
        <div class="max-w-2xl">
          <p class="font-mono text-xs uppercase tracking-[0.24em] text-ember">FAQ</p>
          <h2 class="mt-3 font-display text-3xl font-bold sm:text-4xl">Questions serious teams ask before they adopt memory infrastructure.</h2>
        </div>
        <div class="mt-10 space-y-4">
          <details class="rounded-3xl bg-white p-6 dark:bg-slate-950" open>
            <summary class="cursor-pointer font-semibold">Is CEXAI another chatbot wrapper?</summary>
            <p class="mt-3 text-slate-600 dark:text-slate-300">No. It is infrastructure for typed knowledge production around LLMs. The product is governed output and reusable system memory.</p>
          </details>
          <details class="rounded-3xl bg-white p-6 dark:bg-slate-950">
            <summary class="cursor-pointer font-semibold">Why typed kinds instead of freeform notes?</summary>
            <p class="mt-3 text-slate-600 dark:text-slate-300">Typed kinds make routing, validation, discovery, and collaboration deterministic. Freeform notes rarely scale operationally.</p>
          </details>
          <details class="rounded-3xl bg-white p-6 dark:bg-slate-950">
            <summary class="cursor-pointer font-semibold">Can this run without a single model vendor?</summary>
            <p class="mt-3 text-slate-600 dark:text-slate-300">Yes. CEXAI is designed to work across multiple runtimes, including local models through Ollama.</p>
          </details>
          <details class="rounded-3xl bg-white p-6 dark:bg-slate-950">
            <summary class="cursor-pointer font-semibold">Where do the artifacts live?</summary>
            <p class="mt-3 text-slate-600 dark:text-slate-300">In your repository as files with explicit metadata, structure, and lineage, not inside a hidden memory service.</p>
          </details>
        </div>
        <div class="mt-8">
          <a href="#cta-final" class="text-sm font-semibold text-ember"
             data-gtm-event="cta_click" data-gtm-section="faq" data-gtm-label="faq-to-cta">
            Request your stress-test walkthrough
          </a>
        </div>
      </div>
    </section>

    <section id="cta-final" aria-label="Final call to action" class="py-16 sm:py-20">
      <div class="mx-auto max-w-5xl px-4 sm:px-6 lg:px-8">
        <div class="rounded-[2rem] bg-[linear-gradient(135deg,#0f172a_0%,#1e293b_45%,#f97316_180%)] p-8 text-white sm:p-12">
          <p class="font-mono text-xs uppercase tracking-[0.24em] text-sand">Final CTA</p>
          <h2 class="mt-3 max-w-3xl font-display text-3xl font-bold sm:text-5xl">If your agents are producing output faster than your org can remember it, your bottleneck is structure.</h2>
          <p class="mt-5 max-w-2xl text-lg text-slate-200">
            Run the CEXAI stress test. See how typed artifacts, governed workflows, and git-native memory change the ceiling on what LLM agents can reliably do.
          </p>
          <div class="mt-8 flex flex-col gap-3 sm:flex-row">
            <a href="mailto:hello@cexai.dev?subject=CEXAI%20Stress%20Test"
               class="rounded-full bg-sand px-6 py-3 text-center font-semibold text-slate-950 transition hover:bg-amber-300"
               data-gtm-event="cta_click" data-gtm-section="final-cta" data-gtm-label="email-demo">
              Book the Stress Test
            </a>
            <a href="#hero"
               class="rounded-full border border-white/30 px-6 py-3 text-center font-semibold transition hover:border-sand hover:text-sand"
               data-gtm-event="cta_click" data-gtm-section="final-cta" data-gtm-label="back-to-top">
              Back to Top
            </a>
          </div>
        </div>
      </div>
    </section>
  </main>

  <footer id="footer" aria-label="Footer" class="border-t border-slate-200 bg-white py-10 dark:border-slate-800 dark:bg-slate-950">
    <div class="mx-auto flex max-w-7xl flex-col gap-8 px-4 sm:px-6 lg:flex-row lg:items-end lg:justify-between lg:px-8">
      <div>
        <p class="font-display text-2xl font-bold">CEXAI</p>
        <p class="mt-2 max-w-md text-sm text-slate-600 dark:text-slate-300">Cognitive Exchange AI. Typed knowledge system for LLM agents. Built for governed output, reusable memory, and serious operating discipline.</p>
        <p class="mt-4 font-mono text-xs uppercase tracking-[0.24em] text-slate-500">Related: [[landing-page-builder]] + [[kc_landing_page]]</p>
      </div>
      <div class="flex flex-col gap-3 text-sm">
        <a href="#features" class="hover:text-ember">Features</a>
        <a href="#pricing" class="hover:text-ember">Pricing</a>
        <a href="#cta-final" class="hover:text-ember">Contact</a>
        <a href="#hero" class="font-semibold text-ember"
           data-gtm-event="cta_click" data-gtm-section="footer" data-gtm-label="footer-return">
          Return to Hero
        </a>
      </div>
    </div>
  </footer>
</body>
</html>
```