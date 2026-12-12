---
title: principle-exhaust-the-design-space
type: skill
level: intermediate
status: draft
hosts: [vs-code, github-copilot-app, claude-desktop, codex]
skills: [principle-exhaust-the-design-space]
updated: 2026-12-11
---

# principle-exhaust-the-design-space

Makes an agent build two or three competing directions for a new interaction and compare them side by side before it commits to one.

## When to use it

A new interaction with no precedent in the product, or a decision that depends on feel, such as timing, motion, or density.

It's one of the principles in the [agent-flow](../agent-flow/README.md) working style, which reads it when its situation comes up. It loads only when invoked by name, so it never runs in a session that didn't ask for it.

## How to invoke it

```text
/principle-exhaust-the-design-space We need a way to reorder saved views.
Nothing in the product uses drag and drop yet. Build two or three directions before you pick.
```

In an agent-flow session, the principle's name is enough to steer: "Exhaust the design space. Give me three directions, not one."

## How it fits with patterns and plays

- [prototype](../prototype/README.md) builds the directions in one session.
- For independent directions, run a [fan-out](../../patterns/fan-out.md) or an [arena](../../patterns/arena.md).

## Files

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | The principle the agent applies |
| [agents/openai.yaml](agents/openai.yaml) | Keeps the skill to by-name only in Codex |
| [LICENSE](LICENSE) | MIT license from the original author |

## Credit and license

Adapted from Exhaust the Design Space in [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, under the MIT license in [LICENSE](LICENSE). It spells out how to build and compare the directions, with design examples. Its wording follows this playbook's glossary.
