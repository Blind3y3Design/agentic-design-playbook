---
title: Context and prompting
type: concept
level: 101
status: stub
hosts: all
skills: []
updated: 2026-12-11
---

# Context and prompting

What an agent can see when it works, and how to frame a task so it has what it needs.

## Outline

- Context is everything in the agent's view: the message, attached files and frames, the instructions file, loaded skills, and earlier turns.
- Framing a task: the artifact, its audience, constraints, and what done looks like.
- What a prompt carries: the goal, the check for done, the evidence you want to see, what you already know, and the real constraints. At first, leave out how to do it and your theory of the cause, so the agent doesn't anchor on them.
- Giving design context: linking frames and components, attaching research, naming the library and tokens.
- Steering with principle names: one short name points at a whole rule the agent has already read, such as "Prove it works. Show me screenshots of the real flow." See [agent-flow](../skills/agent-flow/README.md#steer-with-principle-names).
- Two ways to improve a brief before you send it. Ask the agent for the expert words for the problem, and for neighboring fields that solved the same problem, then rewrite the brief with them. Or ask for a deeper task rather than a bigger one: what a top professional would do, the rawest material to start from, the methods they'd use, and what would show the result is right. Both come from pstack's `reframe` and `sharpen` skills.
- When to start a fresh session instead of continuing a long one. See [Pause and resume long work](../plays/pause-and-resume-long-work.md).
- What belongs in the instructions file, and what belongs in a single message.

## Open questions

- Which design-specific framing examples are worth collecting here first?
