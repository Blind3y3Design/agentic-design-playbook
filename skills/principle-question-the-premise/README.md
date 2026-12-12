---
title: principle-question-the-premise
type: skill
level: intermediate
status: draft
hosts: [vs-code, github-copilot-app, claude-desktop, codex]
skills: [principle-question-the-premise]
updated: 2026-12-11
---

# principle-question-the-premise

Makes an agent stop trying fixes after two have failed, write down the assumption they shared, and test it.

## When to use it

Two or more fixes for the same problem have failed the same check, such as a button that still tests poorly after two color changes.

It's one of the principles in the [agent-flow](../agent-flow/README.md) working style, which reads it when its situation comes up. It loads only when invoked by name, so it never runs in a session that didn't ask for it.

## How to invoke it

```text
/principle-question-the-premise We've restyled the upgrade button twice and the click rate hasn't moved.
Here are both test results: <links>.
```

In an agent-flow session, the principle's name is enough to steer: "Question the premise. What did both fixes assume?"

## How it fits with patterns and plays

- It breaks a [loop](../../patterns/loop.md) that keeps failing the same check.
- Its test is [verification](../../patterns/verification.md) of the assumption, not of the fix.

## Files

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | The principle the agent applies |
| [agents/openai.yaml](agents/openai.yaml) | Keeps the skill to by-name only in Codex |
| [LICENSE](LICENSE) | MIT license from the original author |

## Credit and license

Adapted from Attack the Premise in [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, under the MIT license in [LICENSE](LICENSE). Renamed for designers, with design examples. Its wording follows this playbook's glossary.
