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

Use a loop when the result can be checked and getting there takes several rounds. The check is what makes the loop useful.

- Fix every contrast failure in a component set, checking each fix with a contrast tool.
- Keep wiring a prototype until every button in the flow leads to a screen.
- Rewrite button labels until each one fits its character limit.
- Rename every layer in a file to the naming convention, then list any that still don't match.

## When not to use it

- **Taste calls with no check.** "Make it feel more premium" gives the agent nothing to check against, so it loops on its own opinion. Use a [fan-out](fan-out.md) to get options, and judge them yourself.
- **Work where every step needs your decision.** Stay in the conversation and approve each step.
- **One-step tasks.** A loop adds overhead when one pass is enough.

## How it works

Every agent loops a little inside a single task: it acts, looks at the result, and acts again. The pattern on this page is about making that loop deliberate. You give it a real check, a limit, and constraints, so it can run longer without you.

```mermaid
flowchart LR
  T[Task and check] --> W[Work]
  W --> C{Check passes?}
  C -->|No, under the limit| W
  C -->|Yes| D[Stop and report evidence]
  C -->|Blocked or over the limit| B[Stop and report what's blocking]
```

Who runs the check matters. When the agent that did the work also decides it's finished, it is grading its own work. A [goal](goal.md) makes the finish line explicit, and pairing it with a separate judge takes that decision away from the agent doing the work.

## How to run it

1. **Write the check first.** Name what will be observed and how, such as "a fresh screenshot of each frame" or "the contrast ratio for every text layer".
2. **Give the agent a way to run the check itself.** This means a tool it can use: a browser, a screenshot, a contrast checker, a script.
3. **State the constraints.** Say what must not change on the way, for example "don't change layout or copy".
4. **Set a limit.** Give a maximum number of rounds, and say what to report if the agent gets blocked.
5. **Start the loop.** In a host that can set a goal, set one. Otherwise put the check, constraints, and limit in the task.
6. **Verify the final artifact yourself.** See [verification](verification.md).

## Host notes

> **Host note: Claude Code.** Its `/loop` command reruns a prompt on a time interval, which makes it a scheduled run (see [host commands](../GLOSSARY.md#host-commands-and-labels)). Each run counts as a loop in this playbook's sense only if it checks the result. For work that should continue until a condition holds, use `/goal`. _Checked 2026-12. Source: [Keep Claude working toward a goal](https://code.claude.com/docs/en/goal)._

## Pitfalls

- **No real check.** The agent declares success based on a proxy, such as its own summary.
- **No limit.** The loop runs long, costs more, and drifts.
- **Drift.** Each round changes things outside the task. State the constraints, and ask for a list of everything that changed.
- **A check that can't fail.** "Looks consistent" always passes. Write a check that has a failure condition.

## Related

- Glossary: [Loop, Goal, Verification](../GLOSSARY.md)
- Patterns: [Goal](goal.md), [Verification](verification.md)
- Skills: [principle-prove-it-works](../skills/principle-prove-it-works/README.md)

## Sources

- [Keep Claude working toward a goal](https://code.claude.com/docs/en/goal), Claude Code docs, checked 2026-12.
