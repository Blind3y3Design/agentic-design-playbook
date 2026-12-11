---
title: Arena
type: pattern
level: deep-dive
status: draft
hosts: all
skills: [arena, principle-prove-it-works]
updated: 2026-12-11
---

# Arena

An arena fans a task out to several seats and judges the candidates against a rubric. Then it picks a base and grafts the best ideas from the other candidates into the base. The [arena skill](../skills/arena/README.md) runs this pattern from start to finish.

## When to use it

- The artifact matters, and the right approach is unclear. The artifact might be a hero direction, the structure of an onboarding flow, a component's set of variants and properties, or a navigation model.
- Several directions seem plausible, and you'd otherwise pick one by instinct.
- You can say what success looks like in a few gradeable criteria.
- The extra cost is worth it. An arena with three seats costs at least three attempts plus a judge.

## When not to use it

- **One approach is obvious.** Build it and run a [loop](loop.md) on it.
- **Revision is cheap.** If a quick revision costs less than three attempts, revise instead.
- **You can't write a rubric.** If success is pure taste, run a [fan-out](fan-out.md) and choose the candidate yourself.
- **You want only options.** A fan-out gives you options without the judging and grafting.

## How it works

An arena has six phases. You write the [rubric](../GLOSSARY.md) before any candidate exists, so it can't favor the candidate you like.

```mermaid
flowchart LR
  F["Frame: brief, rubric, seats"] --> O[Fan out]
  O --> J[Cross-judge]
  O --> P[Pick a base]
  J --> P
  P --> G[Graft]
  G --> V[Verify]
```

### 1. Frame

Every seat gets the same brief, so the brief is the contract. Before anything runs, write down four things:

- **The artifact** each seat produces.
- **The rubric**: three to six gradeable criteria. The judge and the designer use it. The seats see only the brief.
- **The seats**: how many, and which model fills each one.
- **A separate location for every seat**, such as a folder, a page, or a frame, so no two seats write to the same place.

Gradeable design criteria name something you can check in the artifact:

| Weak criterion | Gradeable criterion |
| --- | --- |
| Feels modern | Uses only type styles and color tokens from the Core library |
| Clear hierarchy | The primary action is the highest-contrast element above the fold at 1280 px and 390 px |
| Accessible | Every text layer meets WCAG AA contrast against its background |
| Good empty state | The empty state names what's missing and offers exactly one action to fix it |

### 2. Fan out

Each [seat](../GLOSSARY.md) produces two things: its [candidate](../GLOSSARY.md), and a short rationale that names the alternatives it considered and rejected. If a seat produces nothing, continue with the other seats and record the dropout.

### 3. Cross-judge

A [judge](../GLOSSARY.md) scores every candidate against every criterion and recommends a base, but edits nothing. The judge sees the candidates labeled only by location, so it doesn't know which model made which. Preferably, the judge runs on a model from a different family than the orchestrator.

### 4. Pick a base

Read every candidate from end to end. Score each one against the rubric yourself. Then compare your scores with the judge's. If you agree, the pick is confirmed. If you disagree, either one of you is biased or the rubric is ambiguous. Before you decide, read both rationales.

The [base](../GLOSSARY.md) is the candidate that a future designer could extend most easily without breaking it. In a tie, choose the simpler one, with cleaner boundaries and fewer parts.

### 5. Graft

Read each losing candidate once more and pick the one or two ideas worth keeping. Rework each [graft](../GLOSSARY.md) into the base as if the base had been designed with it from the start. Carry the graft through every screen, name, and example it touches. The result must still read as one design.

- **If the candidates converge** on the same shape, the convergence is a strong signal. Record it and ship the shared shape without grafts.
- **If the candidates diverge widely**, the brief is too loose. Reframe it and run the arena again.

### 6. Verify

The combined artifact gets the same scrutiny as any other. [Verify](verification.md) the real artifact: render it, click through it, and read the actual values. If verification finds a problem, trace it back. Either the frame was wrong, or a candidate had the fix and the graft was missed. If the frame was wrong, reframe and rerun.

### What you get

You get one combined artifact, plus a synthesis note beside it that records:

- the running mode
- the model in each seat
- the base, the grafts and where each came from, and what was rejected and why
- any dropouts
- the judge's verdict
- the verification result

## Running modes

| Mode | When | Trade-off |
| --- | --- | --- |
| Parallel | The host can start subagents | Each seat has its own context, so the candidates are truly independent |
| Sequential | The host can't start subagents | One agent writes each candidate in turn and sees the earlier ones. There's no independent judge, so grade more strictly, and record both limits in the synthesis note |

## Choosing models

- Spread the seats across at least two model families. Different families have different tendencies, and that difference produces useful range.
- When the work is mostly production rather than judgment, put the same model in every seat. Generating many similar variants is one example.
- Pick the judge from a different family than the orchestrator.
- To skip the model question on every run, add these two lines to the project's instructions file:

```text
arena runners: <model>, <model>, <model>
arena cross-judge pool: <model>, <model>
```

## How to run it

1. Install the [arena skill](../skills/arena/README.md) in your host.
2. Gather the shared grounding where every seat can read it: the brief, brand guidelines, research, and constraints.
3. Invoke the arena skill by name. The skill runs only when you invoke it. For example:

```text
/arena Design the empty state for the Saved Searches page.
Grounding: the Saved Searches frames, the Core library, and the research summary in research/saved-searches.md.
Constraints: desktop and mobile; uses existing components only.
```

4. Approve or adjust the rubric and the seats that the skill proposes.
5. Before you accept the pick, read the candidates yourself.
6. Verify the combined artifact.

## Host notes

> **Host note: Figma.** Neither Figma agent documents subagents. The Figma agent chooses its model automatically, and Figma Make uses one model per prompt. As a result, the arena runs in sequential mode, with one model in every seat. In Figma Make, after you switch models, the next prompt can't invoke a skill. Pick the model, send one prompt, then invoke `/arena`. _Checked 2026-12. Sources: [Custom skills](https://help.figma.com/hc/en-us/articles/40283639496599-Create-and-manage-custom-skills-in-Figma), [Figma's approach to AI](https://www.figma.com/ai/our-approach/)._

## Pitfalls

- **Writing the rubric after seeing the candidates.** The rubric then favors your favorite candidate.
- **Shared locations.** Two seats that write to one page overwrite each other or converge.
- **Grafting too much.** Five grafts make a result that no longer reads as one design. Take one or two ideas per losing candidate.
- **A judge from the same family.** It misses what the seats miss.
- **Picking a base on polish.** Score against the rubric, not against finish.

## Related

- Glossary: [Arena, Seat, Candidate, Rubric, Base, Graft, Judge](../GLOSSARY.md)
- Patterns: [Fan-out](fan-out.md), [Verification](verification.md), [Review](review.md)
- Plays: [Explore directions with an arena](../plays/explore-directions-with-an-arena.md)
- Skills: [arena](../skills/arena/README.md), [principle-prove-it-works](../skills/principle-prove-it-works/README.md)

## Sources

- [arena skill](../skills/arena/SKILL.md) in this playbook.
