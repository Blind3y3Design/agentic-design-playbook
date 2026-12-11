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

Makes an agent build and sharpen a project's vocabulary as you work. It challenges fuzzy or conflicting terms, writes settled terms to `GLOSSARY.md` straight away, and offers a decision record only for decisions that are hard to reverse.

## When to use it

- The words are the problem: two people mean different things by "component", or one word does three jobs.
- You are starting a project and want its vocabulary agreed before files and frames get named.
- You are maintaining this playbook. [AGENTS.md](../../AGENTS.md#vocabulary) requires it whenever a term is new or contested.

Hosts may load it on their own when a conversation turns to terminology, but this is unreliable. Invoke it by name when you are changing the vocabulary.

## How to invoke it

```text
/domain-modeling We keep saying "template", "starter", and "kit" for the same thing.
Help me settle one term and record it.
```

The skill works best when:

- `GLOSSARY.md` changes during the conversation, not in a burst at the end.
- New entries define what a thing is in one or two sentences, with rejected words under `_Avoid_`.
- It declines to write a decision record when a decision fails any of the three tests: hard to reverse, surprising without context, and the result of a real trade-off.

## How it fits with patterns and plays

- This playbook's [GLOSSARY.md](../../GLOSSARY.md) was written with it.
- It also offers decision records (ADRs) for decisions that pass its three tests. Suggest one to the designer and write it only if they agree. See [AGENTS.md](../../AGENTS.md#decisions).
- Settling the words before a [fan-out](../../patterns/fan-out.md) or an [arena](../../patterns/arena.md) keeps every seat's brief unambiguous.

## Pitfalls

- **A glossary that turns into a spec.** The glossary holds definitions only. If it fills with how-to details, ask the agent to cut them.
- **An unreviewed glossary.** A glossary an agent wrote without the designer's agreement is worse than none, because later sessions treat it as true.
- **Vocabulary the designer doesn't understand.** The skill enforces precision. It can't supply understanding you don't yet have.

## Files

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | The workflow the agent follows |
| [GLOSSARY-FORMAT.md](GLOSSARY-FORMAT.md) | The format for `GLOSSARY.md` |
| [ADR-FORMAT.md](ADR-FORMAT.md) | The format for decision records and when to offer one |
| [agents/openai.yaml](agents/openai.yaml) | The display name for Codex |
| [LICENSE](LICENSE) | MIT license from the original author |

Keep the whole folder together when you install it. `SKILL.md` links to the two format files.

## Credit and license

Written by Matt Pocock in [mattpocock/skills](https://github.com/mattpocock/skills), under the MIT license in [LICENSE](LICENSE). Changed here only to match this playbook's glossary: "the user" became "the designer".

## Sources

- [The /domain-modeling skill](https://www.aihero.dev/skills-domain-modeling), AI Hero, checked 2026-12.
