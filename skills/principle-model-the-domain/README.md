---
title: principle-model-the-domain
type: skill
level: intermediate
status: draft
hosts: [vs-code, github-copilot-app, claude-desktop, codex]
skills: [principle-model-the-domain]
updated: 2026-12-11
---

# principle-model-the-domain

Makes an agent encode a repeated design decision once, as a token, a component property, or a variant, so a wrong combination can't be chosen.

## When to use it

The same decision shows up in many places, such as a color override on 30 instances, or two settings must always change together.

It's one of the principles in the [agent-flow](../agent-flow/README.md) working style, which reads it when its situation comes up. It loads only when invoked by name, so it never runs in a session that didn't ask for it.

## How to invoke it

```text
/principle-model-the-domain Every card in the dashboard file has a corner radius of 12 px set by hand.
Fix it at the source.
```

In an agent-flow session, the principle's name is enough to steer: "Model the domain. Make it a token, not 30 overrides."

## How it fits with patterns and plays

- It's the structure [Smallest change](../principle-smallest-change/README.md) points to when a decision repeats.
- In [Restructure components without visual changes](../../plays/restructure-components-without-visual-changes.md), it names the target structure.

## Files

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | The principle the agent applies |
| [agents/openai.yaml](agents/openai.yaml) | Keeps the skill to by-name only in Codex |
| [LICENSE](LICENSE) | MIT license from the original author |

## Credit and license

Adapted from Model the Domain in [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, under the MIT license in [LICENSE](LICENSE). Its examples are tokens, component properties, and variants instead of data structures. It adds one idea from pstack's Type System Discipline: make a wrong combination impossible to choose. Its wording follows this playbook's glossary.
