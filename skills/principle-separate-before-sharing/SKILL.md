---
name: principle-separate-before-sharing
description: "Apply when several agents, or an agent and a person, might edit the same file, page, frame, branch, or component at once. Give each its own space first, and combine the results in one place afterward. Use only when invoked by name, or when agent-flow reads it."
disable-model-invocation: true
license: MIT
metadata:
  upstream: "https://github.com/cursor/plugins/tree/main/pstack/skills/principle-separate-before-serializing-shared-state"
---

# Separate before sharing

When several agents might edit the same file, page, frame, or component, first ask whether they need to share it at all.

- Give each agent its own space by default: a page, a frame, a branch, a duplicate file, or a folder.
- Combine the results once, in one place, after they finish.
- Two agents editing different layers of one frame still share it. Separate them.
- When one shared file is truly required, take turns: one agent edits at a time, in phases. An instruction such as "don't touch each other's frames" doesn't keep agents apart.

The sign you skipped this: two agents overwrote each other's work, or their candidates converged because each could see the other's.

---

Adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan (MIT).
