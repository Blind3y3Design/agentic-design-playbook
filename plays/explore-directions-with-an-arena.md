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

Choose a direction for a key screen when several directions seem plausible. You end up with one combined direction, a synthesis note explaining how it was chosen, and a review of the result against your criteria.

## Use this play when

- "We have three ways this could go and no strong reason to pick one."
- "The first thing the agent made looks like every other generated page."
- "I need to show the team why we chose this direction, not just the direction."

## You need

- The brief: what the screen is for, who uses it, and the one action it must support.
- The grounding every seat can read: brand guidelines, the component library, relevant research, and existing screens it has to sit next to.
- A host that can start subagents, for independent candidates. Other hosts work in sequential mode, with the limits described in [Arena](../patterns/arena.md#running-modes).
- These skills installed: [arena](../skills/arena/README.md), [frontend-design](../skills/frontend-design/README.md), [adversarial-design-review](../skills/adversarial-design-review/README.md), and [principle-prove-it-works](../skills/principle-prove-it-works/README.md).

## Steps

### 1. Gather the grounding

Put the brief, constraints, and references in one place every agent can read, such as a folder, a page, or a linked document. Anything that isn't within reach doesn't exist for the seats.

### 2. Write the criteria

Write three to six gradeable criteria before anything is generated. Mark any criterion that must pass, such as accessibility or the use of existing components, as a gate. These become the arena's [rubric](../GLOSSARY.md) and, later, the review's criteria. See the table of weak and gradeable criteria in [Arena](../patterns/arena.md#1-frame).

### 3. Run the arena

Invoke `/arena` with the brief, the grounding, and the criteria. Ask each seat to apply the frontend-design skill, so the candidates make deliberate visual choices instead of falling back on defaults. Spread the seats across model families.

```text
/arena Design the first-run screen for the Team Library.
Grounding: the Team Library frames, the Core library, and research/team-library-interviews.md.
Criteria: the ones in briefs/team-library-first-run.md. C1 and C2 are gates.
Each seat applies the frontend-design skill. Three seats across at least two model families.
```

### 4. Read every candidate yourself

Before you accept the pick, read every candidate from start to finish and score it against the criteria yourself. The [judge](../GLOSSARY.md) is a second opinion, not the decision.

### 5. Review the combined direction

Run an adversarial design review in `criteria` mode on the combined result, using the same criteria. A gate that is unmet or only partly met sends the direction back for revision. A gate the review couldn't demonstrate needs a test before you decide. See [Review](../patterns/review.md).

### 6. Verify the real artifact

Render it at the sizes that matter and click through any interaction. Check the values the criteria name, such as contrast and token use, on the real file. See [Verification](../patterns/verification.md).

### 7. Share the reasoning

Share the combined direction alongside the synthesis note and the review's decision. The note shows which candidate became the base, what was grafted in from the others, and why.

## What good looks like

- The combined direction passes every gate when checked on the real artifact.
- The synthesis note names the base, each graft and where it came from, and what was rejected.
- Someone who wasn't in the room can follow why this direction won.

## Host notes

> **Host note: Figma.** Only the first skill named in a prompt is invoked, so frontend-design won't load alongside `/arena`. Invoke `/frontend-design` in its own prompt first, then `/arena` in the next. The arena runs in sequential mode there; see [Arena](../patterns/arena.md#host-notes). _Checked 2026-12. Source: [Custom skills](https://help.figma.com/hc/en-us/articles/40283639496599-Create-and-manage-custom-skills-in-Figma). The two-prompt workaround is unverified._

## Pitfalls

- **Writing the criteria after seeing the candidates.**
- **Letting the judge decide.** Read the candidates yourself.
- **Skipping the review because the arena already judged.** The arena's judge compares candidates with each other; the review tests the result against your gates.

## Related

- Patterns: [Arena](../patterns/arena.md), [Fan-out](../patterns/fan-out.md), [Review](../patterns/review.md), [Verification](../patterns/verification.md)
- Skills: [arena](../skills/arena/README.md), [frontend-design](../skills/frontend-design/README.md), [adversarial-design-review](../skills/adversarial-design-review/README.md)
- Other plays: [Review concepts before handoff](review-concepts-before-handoff.md)
