---
title: principle-show-dont-ask
type: skill
level: intermediate
status: draft
hosts: [vs-code, github-copilot-app, claude-desktop, codex]
skills: [principle-show-dont-ask]
updated: 2026-12-11
---

# principle-show-dont-ask

Makes an agent do work it can undo and show the result, instead of stopping to ask whether to do it.

## When to use it

An agent is about to ask "should I do X?" about work it can undo, such as which of two layouts to try first.

It's one of the principles in the [agent-flow](../agent-flow/README.md) working style, which reads it when its situation comes up. It loads only when invoked by name, so it never runs in a session that didn't ask for it.

## How to invoke it

```text
/principle-show-dont-ask Don't ask me which empty state to try.
Build both on a duplicate page and show me.
```

In an agent-flow session, the principle's name is enough to steer: "Show, don't ask. Build both and show me."

## How it fits with patterns and plays

- It keeps a [loop](../../patterns/loop.md) running while you're away.
- Its list of actions to pause for matches the "Always pause" list in [agent-flow](../agent-flow/README.md).

## Files

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | The principle the agent applies |
| [agents/openai.yaml](agents/openai.yaml) | Keeps the skill to by-name only in Codex |
| [LICENSE](LICENSE) | MIT license from the original author |

## Credit and license

Adapted from Never Block on the Human in [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, under the MIT license in [LICENSE](LICENSE). Renamed for designers. Its list of actions to pause for covers design actions, such as publishing a library and merging into the main file. Its wording follows this playbook's glossary.
