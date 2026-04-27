---
name: Feature request
about: Suggest an idea for CEXAI
title: '[FEATURE] '
labels: enhancement, triage
assignees: ''
---

## Apply the Taxonomy Hygiene Test FIRST

Before requesting a new kind / new pillar / new nucleus, apply the 5-question test from `.claude/rules/composable-crew.md` and `_docs/specs/spec_repo_clarity_and_runtime_parity.md`:

1. Can it be a **config field** on an existing kind?
2. Can it be an **instance** of an existing kind?
3. Can it be a **composition** (crew_template, collaboration_pattern, workflow)?
4. Can it be a **tool wrapper** over existing primitives?
5. Only if ALL four answers are NO: this might be a new kind.

If your feature passes 1-4, it's not a new-kind request — it's an instance/composition request, which is welcome.

## What problem does this solve?

Describe the use case in 1-2 sentences. What can't you do today that this would enable?

## Proposed solution

**Composition path** (if it fits an existing kind):
- Existing kind: `{kind}`
- What field/config/instance is needed:

**OR new-kind proposal** (only if all 5 questions = NO):
- Proposed kind name:
- Proposed pillar (P01-P12):
- Boundary against existing kinds:

## Acceptance criteria

- [ ] Adheres to taxonomy hygiene rule (no bloat)
- [ ] Has builder ISOs (12, one per pillar) if it's a new kind
- [ ] Quality gate >= 9.0
- [ ] Includes example in `examples/`
- [ ] Documents in `docs/glossary.md` if introducing a new term

## Alternatives considered

What else did you try? What's the trade-off vs the proposed solution?

## Additional context

Screenshots, references, or links to similar implementations elsewhere.
