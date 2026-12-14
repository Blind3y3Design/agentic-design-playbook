---
title: Patterns
type: index
level: 101
status: draft
hosts: all
skills: []
updated: 2026-12-14
---

# Patterns

A pattern is a reusable arrangement of agents and checks that works for any design job. Plays combine patterns to get a specific design job done.

| Pattern | Level | Status | Use it when |
| --- | --- | --- | --- |
| [Loop](loop.md) | 101 | draft | You can check the result, and the agent needs several rounds to reach it |
| [Verification](verification.md) | 101 | draft | An agent says it has finished |
| [Goal](goal.md) | intermediate | draft | A loop should run until a stated condition holds |
| [Autonomous run](autonomous-run.md) | intermediate | draft | You hand off a task, do other work, and want a trail to pick up from |
| [Fan-out](fan-out.md) | intermediate | draft | You want several independent attempts at the same task |
| [Swarm](swarm.md) | intermediate | draft | A large task divides into independent parts of the same kind |
| [Agent team](agent-team.md) | intermediate | draft | A job needs several distinct roles under one orchestrator |
| [Review](review.md) | intermediate | stub | A design needs judging against its goal and criteria |
| [Arena](arena.md) | deep-dive | draft | The right approach is unclear and the artifact justifies several attempts plus a judge |
| [Council](council.md) | deep-dive | stub | A decision is open and costly to get wrong, and no artifact exists yet |

## Choosing a multi-agent pattern

```mermaid
flowchart TB
  Q{What does each agent do?}
  Q -->|The same whole task| F[Fan-out]
  F -->|Add a judge, a base, and grafts| A[Arena]
  Q -->|The same kind of job on a different part| S[Swarm]
  Q -->|A distinct job| T[Agent team]
```

Any of these can run inside a [loop](loop.md) that a [goal](goal.md) ends. Every one of them ends with [verification](verification.md).
