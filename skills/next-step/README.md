---
title: next-step
type: skill
level: 101
status: draft
hosts: all
skills: [next-step]
updated: 2026-12-18
---

# next-step

Helps you choose one thing to try with an agent and explains why it fits your design.

## When to use it

Use it when you know the design problem but don't know what to ask an agent to do. Your host can load it when you ask how to get started with an agent. You can also invoke it by name.

For the basics, start with [Agentic workflows 101](../../fundamentals/agentic-workflows-101.md). Once you [install next-step](../README.md#install-the-skills), you don't need access to the playbook or any other skills.

## How to invoke it

```text
/next-step I'm new to the team. I want to understand what happens
when a saved card expires in [checkout flow]. Where do I start?
```

The agent can suggest [Explain how a flow or library works](../../plays/explain-how-a-flow-or-library-works.md). You need to trace an existing path, so the agent gives you a request you can use without changing the design:

```text
Walk me through checkout with an expired saved card.
Name the frame that shows each step. Don't edit anything.
```

If you say only "I'm working on checkout," the agent asks one question at a time. For example, "What do you want to find out or change about checkout?" If you can't answer follow-up questions, include that detail in your first message.

The agent stops at the suggestion. You decide whether to try it.

## How it fits with patterns and plays

The skill suggests one [play](../../plays/README.md), [pattern](../../patterns/README.md), or [skill](../README.md). It explains the [terms](../../GLOSSARY.md) it uses.

- To check whether a change works, try [verification](../../patterns/verification.md). Open the current prototype and try the path yourself.
- To choose between two interactions, try [prototype](../prototype/README.md). It lets you try both before you build either into the product.
- For longer work you want to hand off, [agent-flow](../agent-flow/README.md) sets limits on what the agent can do alone. It needs a host that reads skill folders and can start other agents.

## Files

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | The questions, suggestions, and definitions in one file |

## Credit and license

Original to this playbook.
