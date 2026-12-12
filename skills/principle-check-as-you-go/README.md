---
title: principle-check-as-you-go
type: skill
level: intermediate
status: draft
hosts: [vs-code, github-copilot-app, claude-desktop, codex]
skills: [principle-check-as-you-go]
updated: 2026-12-11
---

# principle-check-as-you-go

Makes an agent capture a baseline, then change one unit at a time and check each one before it moves to the next.

## When to use it

A sweep across many screens or components, a library migration, or any run of similar edits.

It's one of the principles in the [agent-flow](../agent-flow/README.md) working style, which reads it when its situation comes up. It loads only when invoked by name, so it never runs in a session that didn't ask for it.

## How to invoke it

```text
/principle-check-as-you-go Move the Forms page from the old input component to the new one.
```

In an agent-flow session, the principle's name is enough to steer: "Check as you go. Screenshot each component before and after."

## How it fits with patterns and plays

- It's the rhythm of a [loop](../../patterns/loop.md): one change, one check.
- [Restructure components without visual changes](../../plays/restructure-components-without-visual-changes.md) runs on it.

## Files

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | The principle the agent applies |
| [agents/openai.yaml](agents/openai.yaml) | Keeps the skill to by-name only in Codex |
| [LICENSE](LICENSE) | MIT license from the original author |

## Credit and license

Adapted from Sequence Work into Verifiable Units in [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, under the MIT license in [LICENSE](LICENSE). Renamed for designers. It drops the advice about commits and pull requests, and its examples are screens and components. Its wording follows this playbook's glossary.
