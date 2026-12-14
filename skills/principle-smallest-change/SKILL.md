---
name: principle-smallest-change
description: "Apply when sizing a change, or when tempted to add a component, variant, property, style, or layer. Make the smallest change that solves the problem, and reuse what exists first. Use only when invoked by name, or when agent-flow reads it."
disable-model-invocation: true
license: MIT
metadata:
  upstream: "https://github.com/cursor/plugins/tree/main/pstack/skills/principle-laziness-protocol"
---

# Smallest change

Make the smallest change that solves the problem.

- Reuse first. Before you add a component, variant, property, style, or token, look for an existing one that does the job.
- Fewer new parts beat a clever new structure.
- Make each decision in one place. Don't repeat the same choice across frames and overrides. See **principle-model-the-domain**.
- Leave out changes that "might help later". Mention them in your reply instead.

The sign you skipped this: a new variant that differs from an existing one by one property, or a detached instance with a local fix.

---

Adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan (MIT).
