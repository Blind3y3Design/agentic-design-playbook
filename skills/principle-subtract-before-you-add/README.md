---
title: principle-subtract-before-you-add
type: skill
level: intermediate
status: draft
hosts: [vs-code, github-copilot-app, claude-desktop, codex]
skills: [principle-subtract-before-you-add]
updated: 2026-12-11
---

# principle-subtract-before-you-add

Makes an agent remove what's unused before it adds anything: dead pages, unused variants, hidden layers, and redundant options.

## When to use it

Adding to a file, flow, or library, or starting a redesign.

It's one of the principles in the [agent-flow](../agent-flow/README.md) working style, which reads it when its situation comes up. It loads only when invoked by name, so it never runs in a session that didn't ask for it.

## How to invoke it

```text
/principle-subtract-before-you-add Before you add the new card sizes, clean up the Card component set.
```

In an agent-flow session, the principle's name is enough to steer: "Subtract before you add. Remove the unused sizes first."

## How it fits with patterns and plays

- It's an early step in [Restructure components without visual changes](../../plays/restructure-components-without-visual-changes.md).
- It pairs with [Smallest change](../principle-smallest-change/README.md).

## Files

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | The principle the agent applies |
| [agents/openai.yaml](agents/openai.yaml) | Keeps the skill to by-name only in Codex |
| [LICENSE](LICENSE) | MIT license from the original author |

## Credit and license

Adapted from Subtract Before You Add in [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, under the MIT license in [LICENSE](LICENSE). Its examples are design examples: pages, frames, layers, and variants instead of code. Its wording follows this playbook's glossary.
