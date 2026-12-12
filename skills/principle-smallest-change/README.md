---
title: principle-smallest-change
type: skill
level: intermediate
status: draft
hosts: [vs-code, github-copilot-app, claude-desktop, codex]
skills: [principle-smallest-change]
updated: 2026-12-11
---

# principle-smallest-change

Makes an agent make the smallest change that solves the problem, and reuse an existing component, variant, or token before it adds one.

## When to use it

Sizing a change, or any moment an agent is about to add a component, variant, property, style, or layer.

It's one of the principles in the [agent-flow](../agent-flow/README.md) working style, which reads it when its situation comes up. It loads only when invoked by name, so it never runs in a session that didn't ask for it.

## How to invoke it

```text
/principle-smallest-change Add a "pending" state to the status badge.
```

In an agent-flow session, the principle's name is enough to steer: "Smallest change. Reuse the Secondary variant instead of adding one."

## How it fits with patterns and plays

- It keeps a [loop](../../patterns/loop.md) from drifting: each round changes only what the check needs.
- It pairs with [Subtract before you add](../principle-subtract-before-you-add/README.md), which removes what's unused before this one adds anything.

## Files

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | The principle the agent applies |
| [agents/openai.yaml](agents/openai.yaml) | Keeps the skill to by-name only in Codex |
| [LICENSE](LICENSE) | MIT license from the original author |

## Credit and license

Adapted from Laziness Protocol in [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, under the MIT license in [LICENSE](LICENSE). Renamed for designers. Its rules are about components, variants, and tokens instead of code. Its wording follows this playbook's glossary.
