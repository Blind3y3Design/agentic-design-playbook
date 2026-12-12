---
title: principle-automate-repeated-work
type: skill
level: intermediate
status: draft
hosts: [vs-code, github-copilot-app, claude-desktop, codex]
skills: [principle-automate-repeated-work]
updated: 2026-12-11
---

# principle-automate-repeated-work

Makes an agent build a rerunnable tool, such as a script, a token, a component property, or a skill, for work that would otherwise repeat by hand.

## When to use it

Work that repeats across many frames, components, files, or screens, such as renaming layers to a convention or swapping a typed color for a token.

It's one of the principles in the [agent-flow](../agent-flow/README.md) working style, which reads it when its situation comes up. It loads only when invoked by name, so it never runs in a session that didn't ask for it.

## How to invoke it

```text
/principle-automate-repeated-work Rename every layer in the Settings file to our naming convention: <link>.
```

In an agent-flow session, the principle's name is enough to steer: "Automate repeated work. Script the renames, then show me the script."

## How it fits with patterns and plays

- When a tool can do the job, it replaces a [swarm](../../patterns/swarm.md) with one run.
- The tool is also the check: rerun it to [verify](../../patterns/verification.md) nothing was missed.

## Files

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | The principle the agent applies |
| [agents/openai.yaml](agents/openai.yaml) | Keeps the skill to by-name only in Codex |
| [LICENSE](LICENSE) | MIT license from the original author |

## Credit and license

Adapted from Build the Lever in [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, under the MIT license in [LICENSE](LICENSE). Renamed for designers. It applies to repeated work rather than to any work that isn't trivial, and its examples are design examples. Its wording follows this playbook's glossary.
