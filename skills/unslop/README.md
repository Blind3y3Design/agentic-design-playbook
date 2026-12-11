---
title: unslop
type: skill
level: 101
status: draft
hosts: all
skills: [unslop]
updated: 2026-12-11
---

# unslop

Makes an agent edit text to remove common AI writing patterns, such as filler, inflated vocabulary, em dashes, and vague attributions, while keeping the meaning and tone.

## When to use it

- Before anyone reads agent-written text: UI copy, research summaries, design rationale, handoff notes, and pull request descriptions.
- On every page of this playbook. [AGENTS.md](../../AGENTS.md#writing-style) makes its rules the house style.

It runs only when you invoke it by name. Hosts don't load it on their own.

## How to invoke it

```text
/unslop Edit the empty-state and error strings in copy/saved-searches.md.
Keep each string under its character limit.
```

## How it fits with patterns and plays

- Plays that use it: [Edit UI copy](../../plays/edit-ui-copy.md).
- [technical-writing](../technical-writing/README.md) applies it to every document it touches.
- Its rules are numbered so other skills and pages can cite them, for example "unslop rule 13" for em dashes.

## Files

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | The numbered writing patterns and their fixes |
| [LICENSE](LICENSE) | MIT license from the original author |

## Credit and license

Written by Lauren Tan in [pstack](https://github.com/cursor/plugins/tree/main/pstack), under the MIT license in [LICENSE](LICENSE). Copied here unchanged.
