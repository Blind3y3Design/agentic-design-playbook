---
title: prototype
type: skill
level: intermediate
status: draft
hosts: all
skills: [prototype]
updated: 2026-12-11
---

# prototype

Makes an agent build a throwaway prototype to settle one design decision. The agent compares a few variants side by side and recommends a direction, with evidence for each variant.

## When to use it

- A design decision is open, and a quick experiment would settle it faster than a discussion. Examples are which layout, which interaction, which density, or how a behavior or timing should feel.
- You want options you didn't think to ask for. The skill tells the agent to propose variations and to throw away an approach that isn't working.

Don't use it when there's no decision to make. If the direction is already set, build the real thing.

Hosts may load it on their own when you ask for a prototype. To be sure, invoke it by name.

## How to invoke it

```text
/prototype Which density works for the Saved Searches table: comfortable, compact, or a toggle?
Use the real column names and sample rows from research/saved-searches.md.
Put the scratch build in scratch/saved-searches-density/.
```

The agent takes these steps:

1. Names the decision the prototype exists to make.
2. Gathers references and asks you to pick directions, when the design space is open.
3. Builds the variants in a scratch location, away from production files, with the lightest tools that show the idea.
4. Puts the variants behind one switcher, or side by side as labeled frames.
5. Checks each variant on the real surface. For a visual decision, the check is a screenshot and a click-through. For a behavioral one, it's the observed timing or results.
6. Recommends a direction, with the tradeoffs and evidence, and says plainly that the prototype is throwaway.

## How it fits with patterns and plays

- Step 5 is [verification](../../patterns/verification.md) on the real surface. It needs a host where the agent can see rendered UI. See the [capability matrix](../../hosts/README.md#capability-matrix).
- One agent builds every variant, in one context, so the variants aren't independent. For independent directions, run a [fan-out](../../patterns/fan-out.md) or an [arena](../../patterns/arena.md). Each seat applies this skill to build its own candidate.
- The prototype settles the decision. The real build is separate work that starts from the chosen direction.

## Host notes

> **Host note: Figma.** The skill is a single file, so you can upload its `SKILL.md` unchanged. Figma invokes only the first skill named in a prompt, so invoke `/prototype` on its own. _Checked 2026-12. Source: [Create and manage custom skills in Figma](https://help.figma.com/hc/en-us/articles/40283639496599-Create-and-manage-custom-skills-in-Figma)._

## Files

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | The six steps the agent follows |
| [LICENSE](LICENSE) | MIT license from the original author |

## Credit and license

Adapted from the prototype playbook in poteto-mode, part of [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, under the MIT license in [LICENSE](LICENSE). These are the changes from the original:

- It stands alone as a skill, with no references to the rest of poteto-mode. The Laziness Protocol line and the hand-offs to poteto-mode's Feature and architect playbooks are gone. So are the skills poteto-mode named for exploring options and driving the browser. Where those references mattered, the step now says what to do directly, such as building two or three competing variants.
- It works in hosts without a file system, with a scratch page or file and labeled frames side by side.
- Its wording follows this playbook's glossary, for example "designer".
