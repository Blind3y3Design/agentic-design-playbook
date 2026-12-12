---
title: principle-make-lessons-stick
type: skill
level: intermediate
status: draft
hosts: [vs-code, github-copilot-app, claude-desktop, codex]
skills: [principle-make-lessons-stick]
updated: 2026-12-11
---

# principle-make-lessons-stick

Makes an agent turn a correction that comes up twice into structure, such as a component property, a token, a check, or a skill edit.

## When to use it

The designer corrects the same thing a second time, or an agent writes the same instruction again.

It's one of the principles in the [agent-flow](../agent-flow/README.md) working style, which reads it when its situation comes up. It loads only when invoked by name, so it never runs in a session that didn't ask for it.

## How to invoke it

```text
/principle-make-lessons-stick This is the second time I've fixed body text set at 15 px.
Make it stop happening.
```

In an agent-flow session, the principle's name is enough to steer: "Make lessons stick. Fix it so this can't happen a third time."

## How it fits with patterns and plays

- [Authoring a skill](../../fundamentals/authoring-a-skill.md) covers how to turn a repeated correction into a skill edit.
- It's how a [loop](../../patterns/loop.md) that keeps drifting gets a better check.

## Files

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | The principle the agent applies |
| [agents/openai.yaml](agents/openai.yaml) | Keeps the skill to by-name only in Codex |
| [LICENSE](LICENSE) | MIT license from the original author |

## Credit and license

Adapted from Encode Lessons in Structure in [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, under the MIT license in [LICENSE](LICENSE). Renamed for designers. Its examples are design fixes, such as a component property, a token, or a skill edit, instead of a lint or a script. Its wording follows this playbook's glossary.
