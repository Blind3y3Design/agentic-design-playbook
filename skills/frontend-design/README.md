---
title: frontend-design
type: skill
level: intermediate
status: draft
hosts: all
skills: [frontend-design]
updated: 2026-12-11
---

# frontend-design

Makes an agent give a new or reworked UI a deliberate visual direction, so the UI doesn't read as a templated default. The direction covers typography, layout, color, motion, and interface copy.

## When to use it

- An agent is building UI, or proposing visual directions, and the first attempt looks like every other generated page.
- You want the agent to plan the direction and check it against the brief before it builds.
- You want interface copy that names actions plainly and keeps the same name through a flow.

Hosts may load it on their own when a task involves building UI. When you want to be sure the agent applies it, invoke it by name.

## How to invoke it

```text
Apply frontend-design. The subject is <product and audience>; the screen's job is <primary job>.
Plan the palette, type, layout, and principles first, check the plan against the brief,
then build. Use only components from <library>.
```

## How it fits with patterns and plays

- Ask every seat in a [fan-out](../../patterns/fan-out.md) or [arena](../../patterns/arena.md) to apply it, so the candidates differ in deliberate ways.
- Its "More on writing in design" section is the starting point for the [Edit UI copy](../../plays/edit-ui-copy.md) play. It's also where [technical-writing](../technical-writing/README.md) sends UI strings.
- Plays that use it: [Explore directions with an arena](../../plays/explore-directions-with-an-arena.md).

## Pitfalls

- **It is written for UI built in code.** Its guidance on CSS selectors doesn't apply to frames, but its principles on type, layout, motion, and copy do.
- **The brief overrides the skill.** When a brief sets a visual direction, the skill follows it, even when that direction is one of the defaults the skill warns about.

## Files

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | The design guidance and process the agent follows |
| [LICENSE.txt](LICENSE.txt) | Apache 2.0 license from the original author |

## Credit and license

Written by Anthropic in [anthropics/skills](https://github.com/anthropics/skills), under the Apache 2.0 license in [LICENSE.txt](LICENSE.txt). Changed here only to match this playbook's glossary, as the notice at the end of `SKILL.md` records.
