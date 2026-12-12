---
title: principle-redesign-from-first-principles
type: skill
level: intermediate
status: draft
hosts: [vs-code, github-copilot-app, claude-desktop, codex]
skills: [principle-redesign-from-first-principles]
updated: 2026-12-11
---

# principle-redesign-from-first-principles

Makes an agent redesign a flow as if a new requirement had been there from the start, instead of adding a banner, modal, or extra step on top.

## When to use it

A new requirement for an existing flow, screen, or component, such as a new user role, a legal notice, or a new plan tier.

It's one of the principles in the [agent-flow](../agent-flow/README.md) working style, which reads it when its situation comes up. It loads only when invoked by name, so it never runs in a session that didn't ask for it.

## How to invoke it

```text
/principle-redesign-from-first-principles Checkout now has to support split payments.
Here's the current flow: <link>.
```

In an agent-flow session, the principle's name is enough to steer: "Redesign from first principles. No banner. Rework the flow."

## How it fits with patterns and plays

- In an [arena](../../patterns/arena.md), it's how a graft goes in: as if the base had been designed with it.
- It pairs with [Subtract before you add](../principle-subtract-before-you-add/README.md) when the old design has parts the new one doesn't need.

## Files

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | The principle the agent applies |
| [agents/openai.yaml](agents/openai.yaml) | Keeps the skill to by-name only in Codex |
| [LICENSE](LICENSE) | MIT license from the original author |

## Credit and license

Adapted from Redesign from First Principles in [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, under the MIT license in [LICENSE](LICENSE). Its examples are design examples: banners, modals, and extra steps instead of code. Its wording follows this playbook's glossary.
