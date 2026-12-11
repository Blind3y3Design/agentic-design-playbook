---
title: Agent team
type: pattern
level: intermediate
status: draft
hosts: all
skills: []
updated: 2026-12-11
---

# Agent team

An agent team is a group of agents under one orchestrator, each doing a distinct job.

## When to use it

- The work needs several kinds of expertise that benefit from separation. For a landing page, the roles might be a researcher who summarizes interviews, a layout designer, a copywriter, and an accessibility checker.
- You want an independent judge. An agent that didn't do the work judges it more honestly than the agent that did.
- If one agent held the research, the design, and the copy at once, its context would fill up.

## When not to use it

- **One agent can do the whole job.** Coordination has a cost.
- **The roles need constant back-and-forth.** Each handoff between agents loses nuance that one conversation keeps.
- **Every agent would do the same job.** That's a [swarm](swarm.md).

## How it works

The [orchestrator](../GLOSSARY.md) breaks the job into roles, writes a brief for each one, starts a [subagent](../GLOSSARY.md) per role, and combines what comes back. Roles hand each other artifacts, such as a research summary, a layout, or a copy deck, rather than whole conversations.

```mermaid
flowchart TB
  D[Designer] --> O[Orchestrator]
  O --> R[Researcher]
  O --> L[Layout designer]
  O --> C[Copywriter]
  R -->|research summary| L
  L -->|layout| C
  C -->|page with copy| J[Judge: accessibility]
  J -->|findings| O
  O --> D
```

## How to run it

1. **Name the roles, and the artifact each one produces.**
2. **Write a brief for each role**: its inputs, its artifact, and what done looks like.
3. **Decide the order.** Some roles can work in parallel. Others hand off in sequence: research, then layout, then copy, then review.
4. **Make any reviewing role a judge.** It scores the work and edits nothing, so its findings stay independent.
5. **Have the orchestrator combine the work**, then [verify](verification.md) the result yourself.

## Host notes

> **Host note: VS Code.** Define each role as a custom agent file in `.github/agents/`, with its own model and tools. An instruction such as "do not edit" doesn't stop a subagent from editing. Give a judge role only read and search tools. _Checked 2026-12. Sources: [Subagents](https://code.visualstudio.com/docs/agents/run/subagents), [Custom agent file reference](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference)._

> **Host note: Claude Code.** Define each role as an agent file in `.claude/agents/`, with a `model` setting. Claude Code also has an experimental feature it calls "agent teams", which Claude Desktop doesn't offer. _Checked 2026-12. Sources: [Subagents](https://code.claude.com/docs/en/sub-agents), [Use Claude Code Desktop](https://code.claude.com/docs/en/desktop)._

## Pitfalls

- **Overlapping roles.** Two agents both decide the headline. Give each decision to exactly one role.
- **Detail lost in summaries.** An orchestrator that reads only summaries misses detail. Ask for the artifacts, not descriptions of them.
- **Too many roles.** Each handoff loses a little detail. Start with two or three roles.

## Related

- Glossary: [Agent team, Orchestrator, Subagent, Judge](../GLOSSARY.md)
- Patterns: [Swarm](swarm.md), [Fan-out](fan-out.md)
