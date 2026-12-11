---
title: arena
type: skill
level: deep-dive
status: draft
hosts: all
skills: [arena]
updated: 2026-12-11
---

# arena

Makes an agent run an [arena](../../patterns/arena.md): several independent attempts at one task on models the designer picks, a judge, a base, grafts, and verification.

## When to use it

Use it when the right approach is unclear, the artifact justifies several attempts, and you can write gradeable criteria. The [Arena](../../patterns/arena.md) pattern page covers when it pays off and when it doesn't.

The skill runs only when you invoke it by name, as `/arena` or "arena this". Hosts don't load it on their own.

## How to invoke it

```text
/arena <the task, in one or two sentences>.
Grounding: <files, frames, or pages every seat should read>.
Constraints: <what must hold>.
Seats: <how many, or "ask me">.
```

The skill then:

1. Proposes a rubric and asks you to choose models for the seats and the judge pool.
2. Offers once to save your model choice as two lines in the project's instructions file.
3. Runs the six phases and leaves one combined artifact with a synthesis note.

## How it fits with patterns and plays

- It runs the [Arena](../../patterns/arena.md) pattern, which starts with a [fan-out](../../patterns/fan-out.md).
- Its last phase applies [principle-prove-it-works](../principle-prove-it-works/README.md) when that skill is installed.
- Plays that use it: [Explore directions with an arena](../../plays/explore-directions-with-an-arena.md).

## Host notes

> **Host note: Figma.** Neither Figma agent documents subagents, and neither lets you choose a model per agent, so arena runs in sequential mode there, with one model in every seat. In Figma Make, after you switch models, the next prompt can't invoke a skill. Pick the model, send one prompt, then invoke `/arena`. _Checked 2026-12. Source: [Custom skills](https://help.figma.com/hc/en-us/articles/40283639496599-Create-and-manage-custom-skills-in-Figma)._

## Files

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | The six-phase arena workflow the agent follows |
| [LICENSE](LICENSE) | MIT license from the original author |

## Credit and license

Adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, under the MIT license in [LICENSE](LICENSE). This version asks the designer which models to use instead of reading fixed model names, runs in sequential mode when the host can't start subagents, and doesn't assume a file system: each seat's location can be a folder, a page, or a frame. Its wording follows this playbook's glossary, for example "designer" and "host".
