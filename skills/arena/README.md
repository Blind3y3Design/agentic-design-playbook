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

Makes an agent run an [arena](../../patterns/arena.md): several independent attempts at one task on models you pick, a judge, a base, grafts, and verification.

## When to use it

Use it when the right approach is unclear, the artifact justifies several attempts, and you can write gradeable criteria. The [Arena](../../patterns/arena.md) pattern page covers when an arena is worth the cost and when it isn't.

The skill runs only when you invoke it by name, as `/arena` or "arena this". Hosts don't load it on their own.

## How to invoke it

```text
/arena <the task, in one or two sentences>.
Grounding: <files, frames, or pages every seat should read>.
Constraints: <what must hold>.
Seats: <how many, or "ask me">.
```

The skill then takes these steps:

1. Proposes a rubric and asks you to choose models for the seats and the judge pool.
2. Offers once to save your model choice as two lines in the project's instructions file.
3. Runs the six phases and leaves one combined artifact with a synthesis note.

## How it fits with patterns and plays

- It runs the [Arena](../../patterns/arena.md) pattern, which starts with a [fan-out](../../patterns/fan-out.md).
- Its last phase applies [principle-prove-it-works](../principle-prove-it-works/README.md) when that skill is installed.
- Plays that use it: [Explore directions with an arena](../../plays/explore-directions-with-an-arena.md).

## Host notes

> **Host note: Figma.** Neither Figma agent documents subagents or lets you choose a model per agent. As a result, arena runs in sequential mode there, with one model in every seat. In Figma Make, after you switch models, your next prompt can't invoke a skill. Pick the model, send one prompt, then invoke `/arena`. _Checked 2026-12. Source: [Custom skills](https://help.figma.com/hc/en-us/articles/40283639496599-Create-and-manage-custom-skills-in-Figma)._

> **Host note: Codex.** Codex ignores `disable-model-invocation`, so the `agents/openai.yaml` file in this folder keeps arena to by-name only. In Codex, invoke it as `$arena`. _Checked 2026-12. Source: [Codex `openai.yaml` reference](https://github.com/openai/codex/blob/d5532b08a11d1af132be7c9e268511aac65172a8/codex-rs/skills/src/assets/samples/skill-creator/references/openai_yaml.md)._

## Files

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | The six-phase arena process the agent follows |
| [agents/openai.yaml](agents/openai.yaml) | Keeps the skill to by-name only in Codex |
| [LICENSE](LICENSE) | MIT license from the original author |

## Credit and license

Adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, under the MIT license in [LICENSE](LICENSE). This version asks the designer which models to use, instead of reading fixed model names. When the host can't start subagents, this version runs in sequential mode. It doesn't assume a file system. Each seat's location can be a folder, a page, or a frame. Its wording follows this playbook's glossary, for example "designer" and "host".
