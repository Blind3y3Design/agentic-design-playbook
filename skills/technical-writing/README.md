---
title: technical-writing
type: skill
level: 101
status: draft
hosts: all
skills: [technical-writing, unslop, frontend-design]
updated: 2026-12-11
---

# technical-writing

Makes an agent write or edit documents to a layered standard: one Diátaxis mode per document, sentences in Google developer style, instructions under Simplified Technical English (STE) rules, and syntax that reads one way only, following Global English.

## When to use it

- Writing or reviewing guidance and documentation: design specs, handoff notes, research summaries, readmes, RFCs, PR descriptions, and commit messages.
- Every page in this playbook. [AGENTS.md](../../AGENTS.md#writing-style) requires it for guidance and documentation.

It runs only when you invoke it by name. Hosts don't load it on their own.

It isn't for interface writing or other non-technical prose. Use [unslop](../unslop/README.md) for those, and for UI strings add your product's copy guidelines or the writing guidance in [frontend-design](../frontend-design/README.md).

## How to invoke it

```text
/technical-writing Rewrite docs/checkout-handoff.md for the engineers building it.
Keep every decision and measurement. Cut anything they don't need to build the screens.
```

## How it fits with patterns and plays

- It applies [unslop](../unslop/README.md) to every document it touches, if unslop is installed. technical-writing sets the structure and sentence rules. unslop removes AI writing patterns.
- Its Diátaxis layer says one document should have one mode: tutorial, how-to, reference, or explanation. This playbook's page [templates](../../templates/) deliberately combine modes in a set order, so on playbook pages the template wins and each section keeps to one mode. The skill says to do exactly that.
- Ask a [judge](../../GLOSSARY.md) to check a document against these rules when the document matters, such as a spec other teams build from.

## Host notes

> **Host note: Figma.** The skill is a single file, so its `SKILL.md` uploads as it is. Only the first skill named in a prompt is invoked, so unslop won't load alongside it: run `/technical-writing`, then `/unslop` in the next prompt. _Checked 2026-12. Source: [Create and manage custom skills in Figma](https://help.figma.com/hc/en-us/articles/40283639496599-Create-and-manage-custom-skills-in-Figma)._

## Files

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | The writing standard the agent follows |
| [LICENSE](LICENSE) | MIT license from the original author |

## Credit and license

Adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, under the MIT license in [LICENSE](LICENSE). Changes from the original:

- It's written for any reader, not only engineers, and its description adds design specs and handoff notes.
- The rules about pstack's own repository are general now: format code snippets the way the project does, rather than always with tabs.
- It applies unslop and frontend-design only if they're installed, and points UI strings to frontend-design's writing guidance.
- It follows a project's page templates when they combine modes, and a project's glossary when it has one.
