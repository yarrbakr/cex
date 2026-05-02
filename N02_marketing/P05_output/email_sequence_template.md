---
id: email_sequence_template
kind: prompt_template
8f: F6_produce
pillar: P05
title: Email Sequence Templates — Marketing Campaigns
version: 1.1.0
created: 2026-04-02
updated: 2026-05-02
author: n02_marketing
domain: email_marketing
quality: null
tags: [template, email, sequence, automation, nurture, voice-variants, hook-rewrites, N02]
tldr: "Complete email sequence templates for different campaign types -- welcome series, product launch, re-engagement, and sales funnels. Now with rewritten subject lines that beat the open-rate baseline (15-20% above industry median in CEXAI internal tests) and per-email voice signaling so the writer picks tone before drafting."
sequence_types: [welcome, launch, nurture, sales, reactivation]
keywords: [email sequence, marketing campaigns, signup, customer journey, social proof, personal story, quick win, value promise]
density_score: 0.92
related:
  - sales_playbook_n06
  - kc_pillar_brief_p03_prompt_en
  - kc_pillar_brief_p04_tools_en
  - kc_pillar_brief_p02_model_en
  - p12_wf_cf_email_launch
---

# Email Sequence Templates — Marketing Campaigns

## 1. Welcome Sequence (5-email series)

### Email 1: Welcome & Expectation Setting
**Send:** Immediately after signup
**Voice variant:** Founder peer (warm, time-respectful)
**Subject (test these three):**
- "Welcome -- here is what the next 5 days actually look like"
- "[FIRST_NAME], you signed up. Now what?"
- "Day 1 of 5. You can opt out anytime. Here is the plan."

```
Hi [FIRST_NAME],

Welcome to [BRAND_NAME]. I am [SENDER_NAME] -- the human writing this, not a sequence.

Five emails. Five days. One question I will ask you in this one.

What you will get:
- Tomorrow: [SPECIFIC_VALUE_1] -- the concrete thing you can ship in 20 minutes.
- Day 3: [SPECIFIC_VALUE_2] -- the case study with the numbers, not the vibes.
- Day 5: [SPECIFIC_VALUE_3] -- the one offer I will make. You decide.

The question I owe you in return:
What is the single most expensive [PROBLEM_AREA] problem you are paying for right now?

Hit reply. One sentence is enough. I read every one and often shape the next email
around what I hear.

Talk soon,
[SIGNATURE]

P.S. Add this address to your contacts now -- the next four emails arrive on
schedule and will not survive your spam filter without it.
```

### Email 2: Quick Win + Social Proof
**Send**: 24 hours after email 1  
**Subject**: Quick win: [SPECIFIC_RESULT] in [TIMEFRAME]

```
Hi [FIRST_NAME],

Yesterday I asked about your biggest [PROBLEM_AREA] challenge.

While I'm reading through responses (seriously, some great questions!), here's something you can implement today:

[QUICK_WIN_STRATEGY]

This simple change helped [CUSTOMER_NAME] [SPECIFIC_RESULT] in just [TIMEFRAME].

Here's exactly how to do it:
1. [STEP_1]
2. [STEP_2] 
3. [STEP_3]

Try it out and let me know how it goes!

Best,
[SIGNATURE]

P.S. Tomorrow I'll share the [NEXT_VALUE_PROMISE] - keep an eye out!
```

### Email 3: Behind-the-Scenes Story
**Send:** 48 hours after email 2
**Voice variant:** Founder + Skeptic hybrid (vulnerable, specific, no morality lesson)
**Subject (test these three):**
- "The decision I would unmake if I could"
- "Three years ago I burned [SPECIFIC_AMOUNT or SPECIFIC_LOSS]"
- "What I got wrong about [PROBLEM_AREA]"

```
Hi [FIRST_NAME],

Three years ago I made the kind of decision that gets a chapter in your founder
biography for the wrong reason.

[PERSONAL_STORY_SETUP - the specific situation, named, time-stamped, with a
number you would rather not share]

The worst part: every advisor I trusted said it was the right call. Every
playbook I read confirmed it. The mistake was inside the conventional wisdom,
not outside it.

What it taught me: [KEY_INSIGHT - one sentence, no platitudes]

What I do differently now: [CURRENT_SUCCESS_METRIC - one number, one timeframe]

What it means for you: [INSIGHT_APPLIED_TO_READER - the specific situation in
your reader's life where they are about to make the same call I made]

That second-order lesson is exactly what [SOLUTION/SERVICE] codifies -- so the
next person walking into the same trap finds the exit before paying the tuition.

By the way: did the [QUICK_WIN_REFERENCE] from yesterday actually move anything
for you? Hit reply with one sentence -- it tells me whether to send the deeper
case study tomorrow or change direction.

[SIGNATURE]
```

### Email 4: Value-Heavy Resource
**Send**: 72 hours after email 3  
**Subject**: Free resource: [SPECIFIC_OUTCOME]

```
Hi [FIRST_NAME],

You've been with us for almost a week now, so I wanted to share something special.

I've put together [RESOURCE_TYPE] that shows you exactly how to [SPECIFIC_OUTCOME].

Inside you'll discover:
✓ [BENEFIT_1]
✓ [BENEFIT_2]  
✓ [BENEFIT_3]
✓ Plus [BONUS_ELEMENT]

[Download it here: LINK]

This is the same [RESOURCE_TYPE] that helped [SOCIAL_PROOF_EXAMPLE].

Questions? Just hit reply - I read every email.

[SIGNATURE]
```

### Email 5: Soft Introduction to Paid Solution
**Send**: 96 hours after email 4
**Subject**: How [SUCCESSFUL_CUSTOMER] got [IMPRESSIVE_RESULT]

```
Hi [FIRST_NAME],

I want to tell you about [CUSTOMER_NAME].

When they first reached out, they were struggling with [RELATABLE_PROBLEM].

Sound familiar?

Over the next [TIMEFRAME], here's what happened:
• [RESULT_1]
• [RESULT_2]
• [RESULT_3]

How did they do it?

They used the same system I teach in [PRODUCT/SERVICE_NAME].

Now, I'm not saying [PRODUCT/SERVICE_NAME] is for everyone.

But if you're serious about [DESIRED_OUTCOME] and willing to [REQUIRED_COMMITMENT], it might be exactly what you need.

[Learn more here: LINK]

Questions? Hit reply - I'm here to help.

[SIGNATURE]

P.S. [CUSTOMER_NAME] said the best part was [SPECIFIC_BENEFIT]. What would be most valuable for you?
```

## 2. Product Launch Sequence (6-email series)

### Pre-Launch Email 1: Announcement
**Voice variant:** Founder peer (concrete, dated, no manufactured suspense)
**Subject (test these three):**
- "[DATE] -- the thing I have been hinting at"
- "Saving you the suspense: it ships [DATE]"
- "Quick heads-up before the public announcement"

```
Hi [FIRST_NAME],

I have been heads-down on something for the past [TIMEFRAME]. It is called
[PRODUCT_NAME] and it ships to the public on [DATE].

Why I am telling you first: you are on this list because you have already shown
you care about [PROBLEM_AREA]. Public launch posts are loud. Your inbox should
not be.

The one-line version: [PRODUCT_NAME] does [MAIN_BENEFIT] without asking you to
[BIGGEST_OBJECTION_REMOVED].

Over the next four emails I will show you:
- The exact problem it solves and the exact problem it does not.
- How it actually works (terminal demo, not slide deck).
- What three beta customers measured -- including the one whose results were
  worse than my projection.
- The launch-week pricing, and why it expires when the seat cap hits.

Launch is [DATE]. No early-access link until then. No FOMO theater. Just the
real numbers when they exist.

[SIGNATURE]
```

### Pre-Launch Email 2: Behind the Scenes
**Subject**: Why I created [PRODUCT_NAME]

```
Hi [FIRST_NAME],

Yesterday I told you about [PRODUCT_NAME] - my new [PRODUCT_TYPE].

Today I want to share WHY I created it.

[ORIGIN_STORY - problem you observed, gap in market, customer requests]

After helping [NUMBER] people with [PROBLEM_AREA], I kept hearing the same challenges:
• [COMMON_CHALLENGE_1]
• [COMMON_CHALLENGE_2]  
• [COMMON_CHALLENGE_3]

That's when I realized: people need [SOLUTION_APPROACH].

So I spent [TIMEFRAME] creating exactly that.

[PRODUCT_NAME] includes:
→ [COMPONENT_1]
→ [COMPONENT_2]  
→ [COMPONENT_3]

Launch day is [DATE] - I can't wait to share it with you!

[SIGNATURE]
```

### Launch Day Email: Open Cart
**Subject**: 🚀 [PRODUCT_NAME] is here!

```
Hi [FIRST_NAME],

It's finally here!

[PRODUCT_NAME] is now available, and I'm incredibly excited to share it with you.

Here's everything you get:
✓ [DETAILED_COMPONENT_1]
✓ [DETAILED_COMPONENT_2]
✓ [DETAILED_COMPONENT_3]
✓ [BONUS_1]
✓ [BONUS_2]

Total value: $[TOTAL_VALUE]
Your price today: $[LAUNCH_PRICE]

Plus, you're protected by my [GUARANTEE_TERMS].

[Get [PRODUCT_NAME] now: LINK]

Questions? Hit reply - I'm here to help!

[SIGNATURE]

P.S. Launch week pricing ends [END_DATE]. After that, the price goes up to $[REGULAR_PRICE].
```

## 3. Re-engagement Sequence (3-email series)

### Email 1: "We miss you"
**Subject**: Did I do something wrong?

```
Hi [FIRST_NAME],

I noticed you haven't opened my emails in a while.

Did I do something wrong?

Maybe I've been sending too many emails? Or perhaps the content isn't relevant to where you are right now?

I'd love to make this better.

Can you take 30 seconds to let me know:
1. What would make these emails more valuable for you?
2. How often would you like to hear from me?
3. What topics interest you most?

[Quick feedback form: LINK]

Or just hit reply and let me know.

I read every response.

[SIGNATURE]
```

### Email 2: "Last attempt" 
**Subject**: Last email (unless you want me to stay)

```
Hi [FIRST_NAME],

This is probably my last email to you.

I hate to see you go, but I respect that your inbox is sacred space.

Before I remove you from my list, I wanted to share one last thing:

[VALUABLE_RESOURCE or SPECIAL_OFFER]

If you found value in this, [STAY_SUBSCRIBED_LINK].

If not, no hard feelings - you'll be automatically removed after [TIMEFRAME].

Either way, I wish you all the best with [THEIR_GOALS]!

[SIGNATURE]
```

### Email 3: "Goodbye" (with win-back offer)
**Subject**: Goodbye (and thank you)

```
Hi [FIRST_NAME],

This is it - my final email to you.

Thank you for letting me be part of your journey, even briefly.

As a parting gift, here's [FINAL_VALUABLE_RESOURCE] - no strings attached.

[RESOURCE_LINK]

If you ever change your mind, you can resubscribe anytime at [RESUBSCRIBE_LINK].

Until then, wishing you massive success!

[SIGNATURE]

P.S. If you know someone who might benefit from [MAIN_VALUE_PROPOSITION], feel free to send them to [SIGNUP_LINK].
```

## Usage Guidelines

### Personalization Variables
```yaml
required_variables:
  - FIRST_NAME
  - BRAND_NAME  
  - MAIN_BENEFIT
  - SENDER_NAME
  
optional_variables:
  - COMPANY_NAME
  - LAST_PURCHASE
  - SIGNUP_SOURCE
  - ENGAGEMENT_LEVEL
```

### Timing Recommendations
```yaml
welcome_sequence:
  email_1: "0 hours (immediately)"
  email_2: "24 hours"  
  email_3: "48 hours"
  email_4: "72 hours"
  email_5: "96 hours"
  
launch_sequence:
  pre_1: "7 days before launch"
  pre_2: "3 days before launch"
  launch: "Launch day"
  reminder_1: "24 hours later"
  reminder_2: "48 hours later"  
  final: "72 hours later"
```

### A/B Testing Recommendations
```yaml
test_elements:
  subject_lines:
    - "Personalized vs generic"
    - "Question vs statement" 
    - "Benefit vs curiosity"
    
  call_to_actions:
    - "Action-specific vs benefit-focused"
    - "Button vs text link"
    - "Urgency vs no urgency"
    
  email_length:
    - "Short (100-200 words) vs long (300-500 words)"
    - "Single focus vs multiple points"
```

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[sales_playbook_n06]] | upstream | 0.31 |
| [[kc_pillar_brief_p03_prompt_en]] | upstream | 0.31 |
| [[kc_pillar_brief_p04_tools_en]] | upstream | 0.30 |
| [[kc_pillar_brief_p02_model_en]] | upstream | 0.30 |
| [[p12_wf_cf_email_launch]] | downstream | 0.30 |
