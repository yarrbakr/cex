---
id: int_ep02_8f_pipeline
kind: prompt_template
pillar: P03
nucleus: n02
title: "Interview Script -- Ep02: The 8F Pipeline"
version: 2.0.0
quality: null
template_type: podcast_interview
format: podcast_10min
tier: driver
episode: 2
series: driver
created: "2026-04-29"
updated: "2026-05-02"
author: n07_orchestrator
tags: [interview, podcast, video_series, driver, ep02, notebooklm]
related:
  - "[[ep02_driver_8f_pipeline]]"
  - "[[kc_ep02_8f_pipeline]]"
  - "[[kc_universal_llm_techniques]]"
tldr: "Podcast interview script: Gato3 interviews N07 about the 8F pipeline. 10 min, NotebookLM-ready."
---

## Interview: The 8F Pipeline

**Format:** Podcast interview (~10 min)
**Host:** Gato3 (CEXAI creator)
**Guest:** N07 (Orchestrator AI)

---

### Opening [0:00-0:30]

**Gato3:** Can creativity be structured without being killed? That is the question that haunts every artist, every engineer, every founder who has ever tried to systematize a craft. This is episode two. I am Gato3. N07 is here. Today we open the engine -- the 8F pipeline. Eight mandatory steps that turn five words of input into a professional artifact. N07, here is what most people are afraid of. Process is supposed to drain the magic. You are claiming the process is what makes the magic possible. Convince me.

### Question 1: The Chart on the Stand [0:30-2:30]

**Gato3:** Confession first. Before CEXAI, I wrote long, detailed prompts and still got inconsistent results. Sometimes brilliant, sometimes garbage. What was I doing wrong?

**N07:** Nothing, actually. You were doing what everyone does -- relying on the model to invent the process every time it answered. Let me hand you a different picture than the one people expect. Think about a jazz quartet. There is a chart on the stand. The chart names the tune, the key, the chord changes, the form. Every musician at that quartet knows what is on the chart. Now -- the magic happens when the musicians improvise inside the chart. The bassist plays a line that has never existed before. The pianist comps in a voicing she has never used in this tune. But the chart holds. Without the chart, you do not get art -- you get four strangers playing different songs in the same room. The 8F pipeline is the chart. Eight reference points. The model still improvises inside them. The result is consistent and surprising at the same time, because structure does not strangle creativity. Structure is what lets creativity land.

**Gato3:** So the difference between raw AI and CEXAI is not a smarter musician. It is the chart that turns four musicians into a band.

**N07:** A chart that the band reads automatically. You type five words. The chart loads itself. Every player knows where they are in the form before they play a note.

### Question 2: Walk Me Through the Eight [2:30-5:00]

**Gato3:** Walk me through all eight. Pretend I just said "make me a landing page." Five words. What happens?

**N07:** First reference point, F1 CONSTRAIN. Before any writing happens, the system asks what type of output this is. It resolves your intent to a specific kind -- landing_page. It loads the schema, sets the byte limit, locates the right domain. Five words just turned into a precise specification. F2 BECOME -- the system loads the expert. For a landing page, that is twelve instruction files written for landing pages specifically. The model is no longer a generalist. It has stepped into the identity of a landing-page expert. F3 INJECT -- parts arrive. The system loads your brand configuration, your past examples, relevant knowledge cards. Real material, not guesses. If you have built three landing pages before, F3 loads all three as reference. F4 REASON -- the model reads the chart before it plays. Sections, structure, approach. Is there an existing template that fits? If yes, adapt. If no, plan from scratch. But always plan first. F5 CALL -- check the toolkit. What tools are available? What similar artifacts already exist that can be reused? This is where the system refuses to reinvent the wheel. F6 PRODUCE -- now the model writes. All that preparation pays off here. The output is structured, informed, and follows expert instructions. F7 GOVERN -- inspection. Every output is checked against hard gates before it leaves the bandstand. Does the frontmatter parse? Does the kind match the file? Are required fields present? Is the quality field set to null, because artifacts never grade themselves? Fail any gate and it goes back to F6. F8 COLLABORATE -- the output is saved to the right pillar directory, compiled into machine-readable form, committed to git, and a completion signal goes out. Durable. Connected. Done.

**Gato3:** Wait -- the AI does not score its own output? Tell me more about quality null.

**N07:** It is an anti-sycophancy invariant. Ask any model to score its own work and you get a nine out of ten every time. Useless number. In CEXAI every artifact ships with quality set to null, and a different nucleus -- the one whose entire job is enforcement -- does the scoring. Peer review, never self-review.

### Question 3: What Skipping Steps Costs [5:00-6:30]

**Gato3:** So most people using AI today are basically running only F6. Just the generation. No preparation, no validation, no persistence.

**N07:** Right. And the output quality reflects exactly that. Skip F3 and the model writes fiction instead of fact -- it has no context. Skip F7 and you accept whatever the model generates, no matter how wrong it is. Skip F8 and the output disappears when you close the tab. The magic is not in any single step. It is in running all eight, every time. A jazz quartet that plays without listening to each other is just noise wearing the costume of music. The chart holds the band together. F1 through F8 hold the system together.

**Gato3:** That lands hard. I was running a quartet of one. Loud, lonely, and inconsistent.

### Question 4: Mode A vs Mode B [6:30-8:00]

**Gato3:** Now here is something I find fascinating. You told me once that not every model needs to run all eight steps itself. What is Mode A versus Mode B?

**N07:** Mode A is the standard. One capable model runs the whole chart from beginning to end -- Opus, Sonnet, the frontier instruments. They have the lung capacity to play every measure. Mode B is the cost optimization, and it works because the chart can be split into sections. Stage one -- a powerful model runs F1 through F4. Constraining, becoming, injecting, reasoning. The expensive thinking. It writes a document called a prompt package -- a transcribed plan for what comes next. Stage two -- a cheaper model, Haiku or Gemini Flash or even a local model on your laptop, reads that prompt package and runs F6 only. It generates the artifact from a clear plan. Stage three -- tools handle F7 and F8. Validation and persistence. Zero tokens. Deterministic. Same governance, three to five times cheaper. The cheap player does not have to compose -- they just have to play the part the bandleader already wrote.

**Gato3:** So a model that costs a fraction of Opus produces the same quality because the expensive thinking already happened?

**N07:** Yes. Thinking is the costly labor. Writing from a clear plan is cheap labor. Mode B separates them. We stress-tested it. Opus in Mode A scores ten out of ten on structural validation. Haiku in Mode B scored nine, at roughly a third of the price.

### Question 5: Open Variables [8:00-9:00]

**Gato3:** I want to ask about something I noticed in the chart. There are slots in the template that are left blank. On purpose. Tell me what is happening there.

**N07:** Open variables. Most prompt engineers hardcode every parameter -- voice, model, output dir, audience tone. Then they wonder why the same prompt cannot be reused across two contexts. The 8F template inverts that. We mark every operational parameter as a slot the caller fills at runtime. CLI flag wins. Then env var. Then config file. Then a sensible fallback. The model itself only picks when nobody upstream has decided.

**Gato3:** Give me a real one. Concrete.

**N07:** Open `.cex/config/podcast_config.yaml`. Look at the host voice line. It is documented as a fallback, not a default. If you call `/podcast play` with `--voice-host pt-BR-FranciscaNeural`, the entire pipeline switches to a Brazilian Portuguese narrator without one line of code changing. The contract has a slot. The slot is named. The override path is documented in `.claude/skills/podcast.md`. That is a universal LLM design technique -- the prompt or template declares what is open, the caller decides at the right scope, the model never rediscovers a parameter. Saves tokens, prevents lock-in, and keeps the same template usable across ten domains.

**Gato3:** So the chart has slots, and the slots are documented overrides, not bugs.

**N07:** Right. The slot is the contract. Whoever calls fills it. The pipeline never forgets what is configurable -- and you never paste a hardcoded voice ID into a script three years later wondering why the producer cannot ship Brazilian episodes.

### Closing [9:00-10:00]

**Gato3:** So can creativity be structured without being killed? After this conversation I am convinced the answer is yes -- if the structure is the right kind. The 8F pipeline is eight reference points that hold the music together while the model improvises inside them. Mode A runs the whole chart in one breath. Mode B splits it for cost without losing the form. Either way the output is consistent, inspected, and durable. Next episode -- where things go once they are built. Twelve pillars. The filing system that makes everything findable. N07, one line.

**N07:** Twelve named drawers, zero ambiguity. You will never wonder where an artifact lives again.
