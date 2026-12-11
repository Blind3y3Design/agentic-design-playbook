---
title: Fan-out
type: pattern
level: intermediate
status: draft
hosts: all
skills: []
updated: 2026-12-11
---

# Fan-out

A fan-out is several agents attempting the same task independently to go broad.

## When to use it

- Exploring directions early, while the right answer is still open.
- Getting real options to bring to a crit, instead of one agent's first idea.
- Avoiding the default: a single agent's first attempt tends to look like everyone else's first attempt.

## When not to use it

- **There's one right answer.** Use a [loop](loop.md) with a check instead.
- **The task divides into different parts.** That's a [swarm](swarm.md).
- **You won't have time to review every candidate.** Each extra candidate adds review time.

## How it works

Every agent gets the same brief and the same inputs. Each one works in its own context and writes to its own location, without seeing the others' work. That independence is what produces range. Using different models adds more range than running the same model several times.

```mermaid
flowchart LR
  B[One brief] --> A1[Agent 1]
  B --> A2[Agent 2]
  B --> A3[Agent 3]
  A1 --> C1[Candidate 1]
  A2 --> C2[Candidate 2]
  A3 --> C3[Candidate 3]
  C1 & C2 & C3 --> D[Designer compares]
```

A fan-out ends when you compare the candidates. If you want a judge to score them and the best ideas combined into one result, run an [arena](arena.md), which starts with a fan-out.

## How to run it

1. **Write one brief.** Every agent gets the same brief, so it is the contract. Include the artifact, its audience, and the constraints.
2. **Give each agent its own location**: a separate folder, page, frame, or document.
3. **Pick how many and which models.** Three is a good start. Mix model families for range.
4. **Start the agents.** In a host that can start subagents, run them in parallel. Otherwise, run each attempt in a fresh session so earlier attempts don't influence later ones.
5. **Compare side by side** against what the design needs, not against polish.

## Host notes

> **Host note: GitHub Copilot app.** Start each attempt as its own session in a new worktree, so attempts can't overwrite each other's files. _Checked 2026-12. Source: [Agent sessions](https://docs.github.com/en/copilot/how-tos/github-copilot-app/agent-sessions)._

> **Host note: Claude Desktop.** In the Code tab, turn on Worktree before starting each attempt's session. _Checked 2026-12. Source: [Use Claude Code Desktop](https://code.claude.com/docs/en/desktop)._

## Pitfalls

- **Shared context.** When the attempts can see each other, they converge.
- **An overly specific brief.** If the brief dictates the layout, every candidate looks the same.
- **Judging on polish.** The most finished-looking candidate isn't always the strongest direction.
- **Too many candidates.** Ten options take longer to review than to produce.

## Related

- Glossary: [Fan-out, Swarm, Arena](../GLOSSARY.md)
- Patterns: [Arena](arena.md), [Swarm](swarm.md)
- Plays: [Explore directions with an arena](../plays/explore-directions-with-an-arena.md)
- Skills: [prototype](../skills/prototype/README.md), for quick variants from one agent when independence matters less than speed
