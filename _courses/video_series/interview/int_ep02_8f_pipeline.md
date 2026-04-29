---
id: int_ep02_8f_pipeline
kind: prompt_template
pillar: P03
nucleus: n02
title: "Interview Script -- Ep02: The 8F Pipeline"
version: 1.0.0
quality: null
template_type: podcast_interview
format: podcast_10min
tier: driver
episode: 2
series: driver
created: "2026-04-29"
updated: "2026-04-29"
author: n07_orchestrator
tags: [interview, podcast, video_series, driver, ep02, notebooklm]
related:
  - "[[ep02_driver_8f_pipeline]]"
  - "[[kc_ep02_8f_pipeline]]"
tldr: "Podcast interview script: Gato3 interviews N07 about the 8F pipeline. 10 min, NotebookLM-ready."
---

## Interview: The 8F Pipeline

**Format:** Podcast interview (~10 min)
**Host:** Gato3 (CEXAI creator)
**Guest:** N07 (Orchestrator AI)

---

### Opening [0:00-0:30]

**Gato3:** Welcome back. Last episode we talked about what CEXAI is -- an AI brain that makes your knowledge permanent. Today we are going inside the brain. N07, everyone wants to know: how does CEXAI turn five words of input into professional output? What is the 8F pipeline?

### Question 1: The Factory Analogy [0:30-2:30]

**Gato3:** Let me start with a confession. Before CEXAI, I would write long, detailed prompts and still get inconsistent results. Sometimes brilliant, sometimes garbage. What was I doing wrong?

**N07:** Nothing. You were doing what everyone does -- relying on the model to figure out the process. Think of it this way. Imagine a car factory where there is no assembly line. Workers show up and build cars however they feel like it that day. Some cars come out perfect. Some have no brakes. Some have the steering wheel on the wrong side. The problem is not the workers -- they are skilled. The problem is the missing process. Eight stations. Every car goes through all eight, in order. Skip one station and you get a defective car. The 8F pipeline is that assembly line for AI output. Eight mandatory steps. Every task. No exceptions. The consistency comes from the process, not from writing better prompts.

**Gato3:** So the quality difference between raw AI and CEXAI is not a smarter model -- it is a checklist?

**N07:** A disciplined, enforced checklist that the system runs automatically. You type five words. The pipeline does the rest. That is the leverage.

### Question 2: Walk Me Through the Eight [2:30-5:00]

**Gato3:** OK, walk me through all eight. Pretend I just said "make me a landing page" -- five words. What happens?

**N07:** Station one, F1 CONSTRAIN. Before any writing starts, the system asks: what type of output is this? It resolves your intent to a specific kind -- landing_page. It loads the schema, sets the byte limit, identifies which domain this belongs to. You said five words; F1 turned that into a precise specification. Station two, F2 BECOME. Now the system loads the expert. For a landing page, that is twelve instruction files written specifically for building landing pages. The AI is no longer a generalist. It has adopted the identity and expertise of a landing page specialist. Station three, F3 INJECT. Parts arrive on the assembly line. The system loads your brand configuration, your past examples, relevant knowledge cards -- real material. Not guesses. If you have built three landing pages before, F3 loads all three as reference material. Station four, F4 REASON. Read the blueprint before you start building. The system plans the sections, the approach, the structure. Is there an existing template that matches? If so, adapt it. If not, plan from scratch. But always plan first. Station five, F5 CALL. Check the toolbox. What tools are available? What similar artifacts already exist that can be reused? This is where the system avoids reinventing the wheel. Station six, F6 PRODUCE. Now the AI writes. All that preparation pays off here. The output is structured, informed by context, following expert instructions. This is the only station most people think about when they use AI. Station seven, F7 GOVERN. Quality inspection. Every output is checked against hard gates before it leaves the factory. Does the frontmatter parse? Does the kind match? Are required fields present? Is the quality score set to null -- because artifacts never self-score? Fail any gate: back to F6. Nothing ships uninspected. Station eight, F8 COLLABORATE. The output is saved to the correct directory, compiled into a machine-readable format, committed to git, and a completion signal is sent. Permanent. Connected. Done.

**Gato3:** Wait, so the AI does not even score its own work? That quality null thing -- tell me more about that.

**N07:** It is an anti-sycophancy invariant. If you ask an AI to score its own output, it gives itself a nine out of ten every time. That is useless. In CEXAI, every artifact ships with quality set to null. A different nucleus -- N05, the quality enforcer -- does the scoring. Peer review, not self-review.

### Question 3: What Happens When You Skip Steps [5:00-6:30]

**Gato3:** So most people using AI today -- they are basically running only station six. Just the generation step. No preparation, no validation, no persistence.

**N07:** Exactly. And the output quality reflects that. Think back to the car factory. If you skip the paint station, the car works but rusts in a year. If you skip the brake station, the car looks fine but kills someone. If you skip the inspection station, defective cars ship and you do not know until customers complain. Every station you skip has a cost. Skip F3 and the AI writes fiction instead of fact -- it has no context. Skip F7 and you accept whatever the model generates, no matter how wrong. Skip F8 and the output disappears when you close the tab. The magic is not in any single station. It is in running all eight, every time.

**Gato3:** That hit home for me. I was basically running a factory with one station and wondering why the output was inconsistent.

### Question 4: Mode A vs Mode B [6:30-8:00]

**Gato3:** Now here is something I find fascinating. You told me once that not every AI model needs to run all eight steps itself. What is Mode A versus Mode B?

**N07:** Great question. Mode A is the standard: one powerful model runs the entire pipeline start to finish. Opus or Sonnet -- frontier models that can handle the full reasoning chain. Mode B is the cost optimization. It decomposes the pipeline into three stages. Stage one: a powerful model runs F1 through F4 -- the thinking, the planning, the context assembly. It writes a document called a prompt package. Stage two: a cheap model -- Haiku, Gemini Flash -- reads that prompt package and runs F6 only. It generates the output following exact instructions. Stage three: tools run F7 and F8 -- validation and persistence. Zero tokens. Deterministic. The result? Same quality. Three to five times cheaper. The cheap model does not need to think -- it just follows the plan the smart model already wrote.

**Gato3:** So you are telling me a model that costs a fraction of Opus can produce the same quality output because the expensive thinking was already done?

**N07:** Precisely. The thinking is the expensive part. The writing is cheap. Mode B separates them. We stress-tested this: Opus Mode A scores ten out of ten on structural validation. Haiku Mode B scores nine out of ten -- and costs roughly a third.

### Question 5: The User Does Not See This [8:00-9:00]

**Gato3:** Let me make sure people understand something. When I use CEXAI, I do not manually run eight steps, right?

**N07:** Correct. You type your intent in natural language. The system runs all eight steps automatically. You see the output and a trace -- a log showing what each step did. But the work is invisible. That is the design. The user should not need to know about F3 INJECT or F7 GOVERN to benefit from them. The pipeline absorbs the knowledge gap between what the user says and what production quality requires. Five words in, governed artifact out.

**Gato3:** That is the leverage principle. The user does the easy part. The pipeline does the hard part.

### Closing [9:00-10:00]

**Gato3:** So the 8F pipeline is eight mandatory steps that turn any input into a governed, validated, permanent artifact. Not a smarter model -- a disciplined process. Mode A runs it all in one shot. Mode B splits it for cost. Either way, the output is consistent, inspected, and permanent. Next episode: the twelve pillars. If 8F is the factory that builds things, the twelve pillars are the warehouse that organizes them. N07, one sentence.

**N07:** Episode three: twelve drawers, zero ambiguity -- you will never wonder where an artifact goes again.
