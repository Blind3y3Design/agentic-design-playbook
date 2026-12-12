---
title: Loop
type: pattern
level: 101
status: draft
hosts: all
skills: [principle-prove-it-works]
updated: 2026-12-11
---

# Loop

A loop is a cycle in which an agent works, checks the result, and continues without being prompted.

## When to use it

Use a loop when you can check the result and the agent needs several rounds to reach it. The check is what makes the loop useful. These tasks suit a loop:

- Fix every contrast failure in a component set, and check each fix with a contrast tool.
- Wire a prototype until every button in the flow leads to a screen.
- Rewrite button labels until each one fits its character limit.
- Rename every layer in a file to the naming convention, then list any layers that still don't match.

## When not to use it

- **Taste decisions with no check.** "Make it feel more premium" gives the agent nothing to check against, so the agent judges each round by its own opinion. Use a [fan-out](fan-out.md) to get options, and judge them yourself.
- **Work where every step needs your decision.** Stay in the conversation and approve each step.
- **One-step tasks.** A loop adds overhead when one pass is enough.

## How it works

Every agent loops a little inside a single task. It acts, looks at the result, and acts again. The pattern on this page makes that loop deliberate. You give the loop a real check, a limit, and constraints, so it can run longer without you.

```mermaid
flowchart LR
  T[Task and check] --> W[Work]
  W --> C{Check passes?}
  C -->|No, under the limit| W
  C -->|Yes| D[Stop and report evidence]
  C -->|Blocked or over the limit| B[Stop and report what's blocking]
```

Who runs the check matters. If the agent that does the work also decides when the work is finished, the agent grades its own work. A [goal](goal.md) makes the condition for finishing explicit. A separate judge, paired with the goal, takes the decision to stop away from the agent doing the work.

## How to run it

1. **Write the check first.** Name what to observe and how. For example, name "a fresh screenshot of each frame" or "the contrast ratio for every text layer".
2. **Give the agent a way to run the check itself.** Provide a tool it can use, such as a browser, a screenshot, a contrast checker, or a script.
3. **State the constraints.** Say what the agent must not change, for example "don't change layout or copy".
4. **Set a limit.** Give a maximum number of rounds. Say what the agent should report if it gets blocked.
5. **Ask for a decision log on long or unattended loops.** A [decision log](../GLOSSARY.md#working-styles) has one row per round: what the agent changed, why, the evidence, and the check result. When you come back, read the log instead of the whole conversation. For a whole job you leave running, from hand-off to pick-up, see [Autonomous run](autonomous-run.md).
6. **Start the loop.** If the host can set a goal, set one. Otherwise, put the check, the constraints, and the limit in the task.
7. **Verify the final artifact yourself.** See [verification](verification.md).

## Host notes

> **Host note: Claude Code.** Its `/loop` command reruns a prompt on a time interval, so the command sets up scheduled runs (see [host commands](../GLOSSARY.md#host-commands-and-labels)). Each run counts as a loop in this playbook's sense only if it checks the result. For work that should continue until a condition holds, use `/goal`. _Checked 2026-12. Source: [Keep Claude working toward a goal](https://code.claude.com/docs/en/goal)._

## Pitfalls

- **No real check.** The agent declares success based on a proxy, such as its own summary.
- **No limit.** The loop runs long, costs more, and drifts.
- **Drift.** Each round changes things outside the task. State the constraints, and ask for a list of everything that changed.
- **A check that can't fail.** "Looks consistent" always passes. Write a check that has a failure condition.

## Related

- Glossary: [Loop, Goal, Verification, Decision log](../GLOSSARY.md)
- Patterns: [Goal](goal.md), [Verification](verification.md), [Autonomous run](autonomous-run.md)
- Skills: [principle-prove-it-works](../skills/principle-prove-it-works/README.md), [agent-flow](../skills/agent-flow/README.md), which keeps a decision log for autonomous runs and other long work

## Sources

- [Keep Claude working toward a goal](https://code.claude.com/docs/en/goal), Claude Code docs, checked 2026-12.
