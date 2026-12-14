---
title: Pause and resume long work
type: play
level: intermediate
status: draft
hosts: all
skills: [agent-flow, principle-prove-it-works]
updated: 2026-12-11
---

# Pause and resume long work

Stop long agent work at a safe point, and pick it up later in a fresh session without redoing what's done. You end up with saved work, a resume note, and a new session that starts where the last one stopped.

## Use this play when

- "It's the end of the day, and the sweep is halfway through."
- "The session is so long that the agent keeps forgetting earlier decisions."
- "I want to continue this on another machine, or in another host."
- "A teammate is taking over the work."

## You need

- A place where the work survives the session, such as a branch, a saved version of the design file, or files on disk.
- A place for the resume note, beside the work.
- The [decision log](../GLOSSARY.md#working-styles), if the work kept one. The [agent-flow](../skills/agent-flow/README.md) skill keeps one for [autonomous runs](../patterns/autonomous-run.md) and other long work.

## Steps

Steps 1 to 4 pause the work. Steps 5 to 8 resume it in a fresh session.

### 1. Stop at a safe point

Tell the agent to pause. It finishes the current step or backs out of it, starts nothing new, and stops any subagents. A pause happens only when you ask for it. "Keep going" and "I'm stepping away" mean the agent doesn't pause.

### 2. Take no action you can't undo

Pausing doesn't publish, merge, or mark anything ready. If nothing was shared before the pause, nothing gets shared because of it.

### 3. Save the work

Save everything where it survives the session. Commit to the branch, save a named version of the design file, or write the files to disk. If the work is broken partway through, the agent says so in the version name or the commit message.

### 4. Write the resume note

The agent writes a note beside the work, for an agent that has never seen this session. The note covers these points:

- The goal.
- What's done, and how each part was checked.
- The current state, including anything half-finished.
- The next steps, in order.
- The key files, pages, and frames.
- Surprises and dead ends, so nobody tries them again.

The agent writes the note from the files and the log, not from memory. If a decision log exists, the note points to it instead of repeating it.

### 5. Start a fresh session with the trail

Start a new session. Point it at the resume note, the decision log, and the work. Tell it that the trail is accurate. It doesn't redo finished work or reopen decisions already made.

### 6. Rebuild the state

The agent reads the trail, then looks at the real state: what's on the branch or in the file, what's saved, and what's still open. For a long trail, a subagent reads it and returns a short timeline.

### 7. Name the resume point

The agent compares what's done with what was planned, and names the next step. It redoes nothing. An urge to "start from scratch to be safe" means it's treating an accurate trail as untrustworthy.

### 8. Verify what it inherits, then continue

Before the agent builds on a claim from the old session, it checks the claim on the real artifact. For example, "every Checkout frame uses Core tokens" gets a fresh check. Checking a claim is quick, and it isn't redoing the work. Then the agent continues, with the play that fits the rest of the work. See [Verification](../patterns/verification.md).

## What good looks like

- The new session's first message names the resume point, and it's the right one.
- Nothing finished is redone.
- Every claim the new session builds on was checked on the real artifact.

## Pitfalls

- **A note written from memory late in a long session.** Long sessions forget. Write the note from the files and the log.
- **Pausing by publishing.** "Save my place" never means publish or merge.
- **Redoing work to be safe.** A fresh session that starts over wastes the first session.
- **Trusting the old report.** "Done" from the previous session is a [proxy](../GLOSSARY.md). Check it.

## Related

- Patterns: [Loop](../patterns/loop.md), [Goal](../patterns/goal.md), [Verification](../patterns/verification.md)
- Skills: [agent-flow](../skills/agent-flow/README.md), [principle-prove-it-works](../skills/principle-prove-it-works/README.md)
- Other plays: [Restructure components without visual changes](restructure-components-without-visual-changes.md), [Explain how a flow or library works](explain-how-a-flow-or-library-works.md)

## Sources

- [Pause safely](https://github.com/cursor/plugins/blob/69cc6836c79e0fe9ec02748f638d76b2caf0f554/pstack/skills/poteto-mode/playbooks/pause-safely.md) and [Session pickup](https://github.com/cursor/plugins/blob/69cc6836c79e0fe9ec02748f638d76b2caf0f554/pstack/skills/poteto-mode/playbooks/session-pickup.md), procedures in pstack's poteto-mode by Lauren Tan, checked 2026-12.
