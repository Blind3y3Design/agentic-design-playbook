---
title: Agentic workflows 101
type: concept
level: 101
status: draft
hosts: all
skills: []
updated: 2026-12-11
---

# Agentic workflows 101

An agentic workflow is design work in which agents take several steps on the designer's behalf. This page covers what an agent is, how working with one changes the designer's job, and the few ideas the rest of the playbook builds on.

## Why it matters for designers

In a plain chat, a model answers one message at a time. An agent takes a task, plans, uses tools to act on real files and frames, checks its own results, and keeps going until it decides it's done. Designers spend less time producing each artifact and more time on three things: framing the task, giving the agent the right context, and judging what comes back.

## The idea

### The parts

| Part | What it is | Design example |
| --- | --- | --- |
| [Model](../GLOSSARY.md) | The language model doing the reasoning | Two models given the same brief will propose different layouts |
| [Host](../GLOSSARY.md) | The app or feature the agent runs in | A code editor, a desktop agent app, a design tool's built-in agent |
| [Tool](../GLOSSARY.md) | An action the host lets the agent take | Read a file, edit a frame, take a screenshot, open a page in a browser |
| [Instructions file](../GLOSSARY.md) | Guidance the host loads into every session in a project | "Use tokens from the Core library. Write UI copy in sentence case." |
| [Skill](../GLOSSARY.md) | A packaged set of instructions the agent loads for a specific job | A review method, a writing style guide, a way of running an arena |

```mermaid
flowchart LR
  D[Designer] -->|task and context| H[Host]
  H --> A[Agent: model plus tools]
  I[Instructions file and skills] --> A
  A -->|acts on| F[Files, frames, pages]
  A -->|reports| R[Artifact]
  R -->|judges| D
```

### What makes it agentic

An agent works in a [loop](../patterns/loop.md): it reads the task, takes an action with a tool, looks at the result, and picks its next step. It stops when it judges the task done, when it's blocked, or when a [goal](../patterns/goal.md) is met. Everything else in this playbook is a way of shaping that loop: giving it a better check, running several loops side by side, or putting a second agent in charge of judging.

### Your three jobs

1. **Frame the task.** Name the artifact, who it is for, and what done looks like. "A clickable prototype of the four onboarding screens, built from the frames on the Onboarding page, where every button leads somewhere" gives the agent a finish line. "Make onboarding better" does not.
2. **Supply the context.** The agent knows only what it can see: your message, the files and frames it can open, the instructions file, and any skills it loads. If the research findings aren't within its reach, they don't exist for it.
3. **Judge the result.** The agent's report that it finished is a [proxy](../GLOSSARY.md). Open the real artifact and look at it. [Verification](../patterns/verification.md) covers how.

### More than one agent

When one agent isn't enough, the playbook uses four arrangements:

- A [fan-out](../patterns/fan-out.md) gives several agents the same task to get a range of options.
- A [swarm](../patterns/swarm.md) splits one big task into parts so several agents finish it faster.
- An [agent team](../patterns/agent-team.md) gives each agent a distinct job, such as research, layout, or copy, under one orchestrator.
- An [arena](../patterns/arena.md) is a fan-out plus a judge: it scores the candidates, picks the strongest, and grafts in the best ideas from the rest.

## In practice

- Ask an agent to turn your frames into a clickable prototype, then open it in a browser and click through every path yourself.
- Put your content guidelines in the project's instructions file so every session writes UI copy in your team's voice.
- When three directions for an empty state all seem plausible, run an arena instead of picking by gut.
- When you need the same check on 40 screens, run a swarm instead of one long session that loses track halfway through.

## Common misconceptions

- **"A better prompt fixes it."** Missing context and an unclear finish line cause more bad results than wording does.
- **"The agent said it's done, so it's done."** The report is a proxy. Check the artifact.
- **"Agents replace design judgment."** Agents produce candidates quickly. Choosing between them, and knowing what to ask for, is design judgment.
- **"Each host needs its own playbook."** The patterns work the same way everywhere. Hosts differ in capabilities, such as whether they can start subagents or load skills, and the playbook calls those out in host notes.

## Where to go next

1. [Anatomy of a setup](anatomy-of-a-setup.md)
2. [Loop](../patterns/loop.md), then [Goal](../patterns/goal.md)
3. [Verification](../patterns/verification.md)
4. [Fan-out](../patterns/fan-out.md), then [Arena](../patterns/arena.md)

## Related

- Glossary: [GLOSSARY.md](../GLOSSARY.md)
- Patterns: [all patterns](../patterns/README.md)
- Plays: [all plays](../plays/README.md)

## Sources

- [Agent Skills specification](https://agentskills.io/specification), checked 2026-12.
