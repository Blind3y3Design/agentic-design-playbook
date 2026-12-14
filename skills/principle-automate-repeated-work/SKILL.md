---
name: principle-automate-repeated-work
description: "Apply when work would repeat by hand across many frames, components, files, or screens. Build what does it and can be rerun, such as a script, a component property, a token, or a skill, instead of doing it by hand. Use only when invoked by name, or when agent-flow reads it."
disable-model-invocation: true
license: MIT
metadata:
  upstream: "https://github.com/cursor/plugins/tree/main/pstack/skills/principle-build-the-lever"
---

# Automate repeated work

When work repeats across many frames, components, or files, build what does it instead of doing it by hand.

- Do the first one by hand. Then build the tool, and check that it reproduces the first one.
- Make it safe to rerun. Running it twice gives the same result as running it once.
- Prefer a tool that gives the same result every time over several agents working by hand. When you do split the work across agents, write the method and the check once, as a brief or a skill, and give every agent the same one.
- Build the smallest thing that does the job: a script, a token, a component property, a find-and-replace rule, or a skill. Never a framework.
- When the work outlives the session, keep the tool with the work so someone can rerun it.

The sign you skipped this: 40 frames edited by hand, and nothing anyone can rerun to check them.

---

Adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan (MIT).
