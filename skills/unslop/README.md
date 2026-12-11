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

Makes an agent edit text to remove common AI writing patterns, such as filler, inflated vocabulary, em dashes, and vague attributions. The agent keeps the meaning and tone.

## When to use it

- On any writing before anyone reads it. It is the general pass for interface writing and other non-technical prose: UI copy, design rationale, moodboard summaries, and messages to the team.
- For UI copy, pair it with the writing guidance in [frontend-design](../frontend-design/README.md).
- For guidance and documentation, use [technical-writing](../technical-writing/README.md) instead. It applies unslop as one of its layers. [AGENTS.md](../../AGENTS.md#writing-style) sets this split for the playbook's own pages.

It runs only when you invoke it by name. Hosts don't load it on their own.

## How to invoke it

```text
/unslop Edit the empty-state and error strings in copy/saved-searches.md.
Keep each string under its character limit.
```

## How it fits with patterns and plays

- Plays that use it: [Edit UI copy](../../plays/edit-ui-copy.md).
- [technical-writing](../technical-writing/README.md) applies this skill to every document it touches.
- Its rules are numbered so other skills and pages can cite them, for example "unslop rule 13" for em dashes.

## Files

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | The numbered writing patterns and their fixes |
| [LICENSE](LICENSE) | MIT license from the original author |

## Credit and license

Written by Lauren Tan in [pstack](https://github.com/cursor/plugins/tree/main/pstack), under the MIT license in [LICENSE](LICENSE). Copied here unchanged.
