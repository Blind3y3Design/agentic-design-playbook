---
title: domain-modeling
type: skill
level: intermediate
status: draft
hosts: all
skills: [domain-modeling]
updated: 2026-12-11
---

# domain-modeling

Makes an agent build and sharpen a project's vocabulary as you work. It challenges vague or conflicting terms and writes each term to `GLOSSARY.md` as soon as it's settled. It offers a decision record only for decisions that are hard to reverse.

## When to use it

- The words are the problem: two people mean different things by "component", or one word does three jobs.
- You're starting a project and want to agree on its vocabulary before anyone names files and frames.
- You're maintaining this playbook. [AGENTS.md](../../AGENTS.md#vocabulary) requires it whenever a term is new or contested.

Hosts may load it on their own when a conversation turns to terminology, but not reliably. When you change the vocabulary, invoke it by name.

## How to invoke it

```text
/domain-modeling We keep saying "template", "starter", and "kit" for the same thing.
Help me settle one term and record it.
```

The skill works best under these conditions:

- `GLOSSARY.md` changes during the conversation, not in a burst at the end.
- New entries define what a thing is in one or two sentences, with rejected words under `_Avoid_`.
- It declines to write a decision record when the decision fails any of its three tests. The tests ask whether a decision is hard to reverse, surprising without context, and the result of a real trade-off.

## How it fits with patterns and plays

- This playbook's [GLOSSARY.md](../../GLOSSARY.md) was written with it.
- It also offers decision records (ADRs) for decisions that pass its three tests. In this playbook, an agent suggests a record to the designer and writes it only if the designer agrees. See [AGENTS.md](../../AGENTS.md#decisions).
- When you settle the words before a [fan-out](../../patterns/fan-out.md) or an [arena](../../patterns/arena.md), every seat gets an unambiguous brief.

## Pitfalls

- **A glossary that turns into a spec.** The glossary holds only definitions. If it fills with how-to details, ask the agent to cut them.
- **An unreviewed glossary.** A glossary that an agent wrote without the designer's agreement is worse than none, because later sessions treat it as true.
- **Vocabulary the designer doesn't understand.** The skill enforces precision. It can't supply understanding you don't have yet.

## Files

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | The process the agent follows |
| [GLOSSARY-FORMAT.md](GLOSSARY-FORMAT.md) | The format for `GLOSSARY.md` |
| [ADR-FORMAT.md](ADR-FORMAT.md) | The format for decision records and when to offer one |
| [agents/openai.yaml](agents/openai.yaml) | The display name for Codex |
| [LICENSE](LICENSE) | MIT license from the original author |

When you install the skill, keep the whole folder together. `SKILL.md` links to the two format files.

## Credit and license

Written by Matt Pocock in [mattpocock/skills](https://github.com/mattpocock/skills), under the MIT license in [LICENSE](LICENSE). Changed here only to match this playbook's glossary: "the user" became "the designer".

## Sources

- [The /domain-modeling skill](https://www.aihero.dev/skills-domain-modeling), AI Hero, checked 2026-12.
