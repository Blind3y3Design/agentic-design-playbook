---
title: principle-separate-before-sharing
type: skill
level: intermediate
status: draft
hosts: [vs-code, github-copilot-app, claude-desktop, codex]
skills: [principle-separate-before-sharing]
updated: 2026-12-11
---

# principle-separate-before-sharing

Makes an agent give every agent its own page, frame, branch, or file before they start, and combine the results in one place afterward.

## When to use it

Several agents, or an agent and a person, might edit the same file at once, such as the seats in an arena or the parts of a swarm.

It's one of the principles in the [agent-flow](../agent-flow/README.md) working style, which reads it when its situation comes up. It loads only when invoked by name, so it never runs in a session that didn't ask for it.

## How to invoke it

```text
/principle-separate-before-sharing Run three directions for the pricing page.
Give each its own page in the file: Direction A, Direction B, and Direction C.
```

In an agent-flow session, the principle's name is enough to steer: "Separate before sharing. One page per direction."

## How it fits with patterns and plays

- Every [fan-out](../../patterns/fan-out.md), [swarm](../../patterns/swarm.md), and [arena](../../patterns/arena.md) needs it. The arena calls it a separate location for every seat.

## Files

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | The principle the agent applies |
| [agents/openai.yaml](agents/openai.yaml) | Keeps the skill to by-name only in Codex |
| [LICENSE](LICENSE) | MIT license from the original author |

## Credit and license

Adapted from Separate Before Serializing Shared State in [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, under the MIT license in [LICENSE](LICENSE). Renamed for designers. Its examples are pages, frames, and branches instead of files and shared state in code. Its wording follows this playbook's glossary.
