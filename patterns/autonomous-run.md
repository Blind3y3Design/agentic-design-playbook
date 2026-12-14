---
title: Autonomous run
type: pattern
level: intermediate
status: draft
hosts: all
skills: [agent-flow, principle-prove-it-works]
updated: 2026-12-11
---

# Autonomous run

An autonomous run is design work an agent carries out on its own while the designer does something else, ending in the result, a [decision log](../GLOSSARY.md#working-styles), and a reply the designer can pick up from. The [agent-flow](../skills/agent-flow/README.md) skill runs this pattern from start to finish.

## When to use it

- The task has a clear end state, and it takes longer than you want to watch. A sweep across a library, the states of a whole flow, a migration, and a set of prototype directions are all examples.
- You'd rather spend that time on other work, and come back to a result you can check.
- You can say what done looks like, and which actions the agent must pause for.

The signal: you'd otherwise sit and approve steps that you'd approve anyway.

## When not to use it

- **Every step needs your taste.** With no check for done, the agent judges each step by its own opinion. Stay in the conversation, or run a [fan-out](fan-out.md) and choose yourself.
- **A short task you're watching anyway.** A log and a clean-up add steps that a two-minute copy fix doesn't need.
- **You can't say what done looks like.** Frame the task first. See [Context and prompting](../fundamentals/context-and-prompting.md).

## How it works

```mermaid
flowchart LR
  H[Hand-off] --> W[Work alone]
  W --> L[Log each decision]
  L --> W
  W -->|Can't undo| P[Pause for the designer]
  W --> C[Check the real artifact]
  C --> X[Clean up]
  X --> R[Pick-up reply]
  R --> D[Designer picks up]
```

An autonomous run has four parts:

1. **The hand-off.** The agent gets the goal, the check for done, the scope, the actions to pause for, and the files or pages it may change.
2. **Working alone.** The agent makes every decision it can undo without asking. It records each one in a decision log, with its reason and its evidence. It checks its work on the real artifact. It pauses only before work it can't undo, or that others build on right away, such as publishing a library.
3. **Clean-up.** Before it reports, the agent removes the scratch and evidence files it created, such as screenshots, scripts, and throwaway prototypes. It keeps the result, the decision log, and everything that existed before. What a deleted file showed goes into the reply or the log first.
4. **Pick-up.** The reply covers the goal, what changed, each decision with its evidence, what the agent checked, what it removed, and what's open. You read the reply, then the log, then [verify](verification.md) the artifact.

An autonomous run is a whole job, from hand-off to pick-up. It can contain a [loop](loop.md) that a [goal](goal.md) ends, a fan-out, or a [swarm](swarm.md).

### What it's for

An autonomous run isn't meant to make a better artifact than a session you watch. Its value is the time you get back, and a trail you can follow when you return. So it records more than a watched session would. Judge it by whether you can follow the trail, whether the folder is clean, and whether it stayed in scope and paused where it should.

## How to run it

1. **Write the hand-off.** Name the goal, the check for done, the files or pages the agent may change, and a limit, such as a time, a number of rounds, or a budget.
2. **Set the host's permissions before you leave.** Instructions don't widen or narrow what a host allows. Permissions that are too tight stop the run at its first approval prompt. Permissions that are too loose let it publish or delete.
3. **Say you're stepping away**, with words such as "keep going" or "run until done", so the agent doesn't stop to ask.
4. **Invoke a working style built for it**, such as agent-flow. In a host without it, put the rules in the hand-off: keep a decision log, check the real artifact, clean up, and end with a reply you can pick up from.
5. **Work on something else.**
6. **Pick it up.** Read the reply, then the log. Follow two or three of the log's evidence pointers. Verify the artifact yourself.
7. **If you need to stop it partway**, follow [Pause and resume long work](../plays/pause-and-resume-long-work.md).

## Host notes

> **Host note: Codex.** A goal doesn't widen what Codex may do. Set its permissions before you leave a goal running. _Checked 2026-12. Source: [Long-running work](https://learn.chatgpt.com/docs/long-running-work)._

> **Host note: GitHub Copilot.** `/goal` starts "Autopilot" mode with a goal. Add `--max-ai-credits N` to cap what the run can spend while you're away. Copilot pauses at the cap until you raise it. _Checked 2026-12. Source: [Copilot CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)._

## Pitfalls

- **A vague check for done.** The agent stops early, or never stops.
- **No log.** You come back to a result you can't trace, and you redo the agent's reasoning yourself.
- **Evidence that points at deleted files.** Clean-up removes screenshots and scripts. The log and the reply state what each one showed, not only where it was.
- **Clutter.** Scratch files left in the project make the result harder to find and harder to trust.
- **Judging it against a session you watched.** Its artifact doesn't have to be better. The trail and the time you get back are the point.

## Related

- Glossary: [Autonomous run, Decision log, Working style, Loop, Goal](../GLOSSARY.md)
- Patterns: [Loop](loop.md), [Goal](goal.md), [Verification](verification.md)
- Plays: [Pause and resume long work](../plays/pause-and-resume-long-work.md), [Test a skill before the team adopts it](../plays/test-a-skill-before-the-team-adopts-it.md)
- Skills: [agent-flow](../skills/agent-flow/README.md), [principle-prove-it-works](../skills/principle-prove-it-works/README.md)

## Sources

- [Autonomous run](https://github.com/cursor/plugins/blob/69cc6836c79e0fe9ec02748f638d76b2caf0f554/pstack/skills/poteto-mode/playbooks/autonomous-run.md), a procedure in pstack's poteto-mode by Lauren Tan, checked 2026-12.
- [Long-running work](https://learn.chatgpt.com/docs/long-running-work), OpenAI's Codex documentation, checked 2026-12.
