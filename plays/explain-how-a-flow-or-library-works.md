---
title: Explain how a flow or library works
type: play
level: 101
status: draft
hosts: all
skills: [principle-prove-it-works, unslop]
updated: 2026-12-11
---

# Explain how a flow or library works

Get an explanation of how a flow, a design file, or a component library works, without changing anything. You end up with an answer in which each claim links to the frame, file, or note it rests on.

## Use this play when

- "Why does the library have two Button components?"
- "How does checkout handle a saved card that has expired?"
- "Which screens still use the old navigation?"
- "Should we keep the stepper or move to a single-page form?"

## You need

- The sources: the design file, the library, the research, the tickets, or the code behind the flow.
- Read access for the agent. It doesn't need edit access.
- For large sources, a host that can start subagents.
- Optional skills: [unslop](../skills/unslop/README.md) for the answer's prose, and [principle-prove-it-works](../skills/principle-prove-it-works/README.md) for checking claims against the real files.

## Steps

### 1. Ask a question, and say it's read-only

Write the question as a question. Say that the agent changes nothing:

```text
Read-only. Don't edit anything.
How does checkout handle a saved card that has expired?
```

### 2. Point the agent at the sources

Link the files, pages, frames, and notes. Say which sources are out of date, such as an old research round, so the agent doesn't treat them as current.

### 3. Send bulk reading to subagents

For a file with hundreds of frames, or a stack of research notes, run a [swarm](../patterns/swarm.md). Each subagent reads one part and returns a short summary with links. The main session keeps the summaries, not the raw content. That leaves room in its context window, the amount of text a model can hold at once, for the answer.

### 4. Ask for a fixed shape

Ask for five sections:

1. Overview
2. Key ideas
3. How it works, step by step
4. Where things live
5. Surprises

Each claim links to the frame, file, or note it rests on. For a decision between options, ask for a table of tradeoffs and a recommendation instead.

### 5. Ask for real judgment

If the question rests on a wrong premise, the agent says so. "Are we sure?" gets an honest answer with reasons, not agreement.

### 6. Check the answer

Open two or three of the links and confirm that each one shows what the answer claims. A claim without a link is labeled inferred or a guess. See [Verification](../patterns/verification.md).

## What good looks like

- Every claim has a link, or a label that says it's inferred or a guess.
- You could follow the links and reach the same answer.
- Nothing in the sources changed.

## Pitfalls

- **The agent fixes what it finds.** Say "read-only" in the first message. Make changes in a separate session, with a play for the change.
- **A summary with no links.** An answer without links is a [proxy](../GLOSSARY.md). You can't check it.
- **Stale sources.** An old research round or an archived page reads as current unless you say otherwise.
- **One long session reads everything.** It loses track partway through. Split the reading across subagents.

## Related

- Patterns: [Swarm](../patterns/swarm.md), [Verification](../patterns/verification.md)
- Skills: [unslop](../skills/unslop/README.md), [principle-prove-it-works](../skills/principle-prove-it-works/README.md)
- Other plays: [Restructure components without visual changes](restructure-components-without-visual-changes.md), [Pause and resume long work](pause-and-resume-long-work.md)

## Sources

- [Investigation](https://github.com/cursor/plugins/blob/69cc6836c79e0fe9ec02748f638d76b2caf0f554/pstack/skills/poteto-mode/playbooks/investigation.md), a procedure in pstack's poteto-mode by Lauren Tan, checked 2026-12.
