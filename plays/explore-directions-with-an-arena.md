---
title: Explore directions with an arena
type: play
level: intermediate
status: draft
hosts: all
skills: [arena, frontend-design, adversarial-design-review, principle-prove-it-works]
updated: 2026-12-11
---

# Explore directions with an arena

Choose a direction for a key screen when several directions seem plausible. You end up with one combined direction, a synthesis note that explains the choice, and a review of the result against your criteria.

## Use this play when

- "We have three ways this could go and no strong reason to pick one."
- "The first thing the agent made looks like every other generated page."
- "I need to show the team why we chose this direction, not just the direction."

## You need

- The brief: what the screen is for, who uses it, and the one action it must support.
- The grounding every seat can read: brand guidelines, the component library, relevant research, and existing screens that the new screen must sit next to.
- A host that can start subagents, for independent candidates. Other hosts work in sequential mode, with the limits described in [Arena](../patterns/arena.md#running-modes).
- These skills installed: [arena](../skills/arena/README.md), [frontend-design](../skills/frontend-design/README.md), [adversarial-design-review](../skills/adversarial-design-review/README.md), and [principle-prove-it-works](../skills/principle-prove-it-works/README.md).

## Steps

### 1. Gather the grounding

Put the brief, constraints, and references in one place every agent can read. For example, use a folder, a page, or a linked document. The seats see nothing outside that place.

### 2. Write the criteria

Before you run the arena, write three to six gradeable criteria. If a criterion must pass, such as accessibility or the use of existing components, mark it as a gate. These criteria become the arena's [rubric](../GLOSSARY.md) and, later, the review's criteria. See the table of weak and gradeable criteria in [Arena](../patterns/arena.md#1-frame).

### 3. Run the arena

Invoke `/arena` with the brief, the grounding, and the criteria. To get deliberate visual choices instead of defaults, ask each seat to apply the frontend-design skill. Spread the seats across model families.

```text
/arena Design the first-run screen for the Team Library.
Grounding: the Team Library frames, the Core library, and research/team-library-interviews.md.
Criteria: the ones in briefs/team-library-first-run.md. C1 and C2 are gates.
Each seat applies the frontend-design skill. Three seats across at least two model families.
```

### 4. Read every candidate yourself

Before you accept the pick, read every candidate from start to finish. Score each one against the criteria yourself. The [judge](../GLOSSARY.md) is a second opinion, not the decision.

### 5. Review the combined direction

Run an adversarial design review on the combined result, in `criteria` mode, with the same criteria. If a gate is unmet or only partly met, send the direction back for revision. When the review couldn't demonstrate a gate, test that gate before you decide. See [Review](../patterns/review.md).

### 6. Verify the real artifact

Render the combined direction at the sizes that matter. Click through any interaction. On the real file, check the values that the criteria name, such as contrast and token use. See [Verification](../patterns/verification.md).

### 7. Share the reasoning

Share the combined direction, the synthesis note, and the review's decision. The note shows which candidate became the base, what was grafted in from the others, and why.

## What good looks like

- The combined direction passes every gate when you check it on the real artifact.
- The synthesis note names the base, each graft and where it came from, and what was rejected.
- Someone who didn't take part in the decision can follow why this direction won.

## Host notes

> **Host note: Figma.** Figma invokes only the first skill that a prompt names, so frontend-design won't load alongside `/arena`. Invoke `/frontend-design` in its own prompt first, then `/arena` in the next. In Figma, the arena runs in sequential mode. See [Arena](../patterns/arena.md#host-notes). _Checked 2026-12. Source: [Custom skills](https://help.figma.com/hc/en-us/articles/40283639496599-Create-and-manage-custom-skills-in-Figma). The two-prompt workaround is unverified._

## Pitfalls

- **Writing the criteria after seeing the candidates.**
- **Letting the judge decide.** Read the candidates yourself.
- **Skipping the review because the arena already judged.** The arena's judge compares candidates with each other. The review tests the result against your gates.

## Related

- Patterns: [Arena](../patterns/arena.md), [Fan-out](../patterns/fan-out.md), [Review](../patterns/review.md), [Verification](../patterns/verification.md)
- Skills: [arena](../skills/arena/README.md), [frontend-design](../skills/frontend-design/README.md), [adversarial-design-review](../skills/adversarial-design-review/README.md)
- Other plays: [Review concepts before handoff](review-concepts-before-handoff.md)
