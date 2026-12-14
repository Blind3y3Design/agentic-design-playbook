---
title: principle-experience-first
type: skill
level: intermediate
status: draft
hosts: [vs-code, github-copilot-app, claude-desktop, codex]
skills: [principle-experience-first]
updated: 2026-12-14
---

# principle-experience-first

Makes an agent choose the user's experience over build convenience when the two conflict, and ship fewer finished features over more rough ones.

## When to use it

Scope, product, or UX tradeoffs: a request that adds a control, a deadline that tempts you to skip error states, or an option nobody can justify.

It's one of the principles in the [agent-flow](../agent-flow/README.md) working style. The host never loads it on its own. agent-flow reads it when its situation comes up, and you can invoke it by name.

## How to invoke it

```text
/principle-experience-first By Friday we can ship saved filters with sharing, export, and bulk edit,
or saved filters alone with every state finished. Recommend one.
```

In an agent-flow session, the principle's name is enough to steer: "Experience first. Finish the error states before you add export."

## How it fits with patterns and plays

- It sets the target when you [exhaust the design space](../principle-exhaust-the-design-space/README.md) or build a [prototype](../prototype/README.md): judge each option by the user's experience.
- In a [review](../../patterns/review.md), it's the lens for findings about scope.

## Files

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | The principle the agent applies |
| [agents/openai.yaml](agents/openai.yaml) | Keeps the skill to by-name only in Codex |
| [LICENSE](LICENSE) | MIT license from the original author |

## Credit and license

Adapted from Experience First in [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, under the MIT license in [LICENSE](LICENSE). Its examples are design examples. It weighs the experience of everyone who uses the work, from the end user to the engineer building from a spec, and keeps "user" for the end user. Its wording follows this playbook's glossary.
