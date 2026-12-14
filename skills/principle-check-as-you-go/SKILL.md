---
name: principle-check-as-you-go
description: "Apply to work across many screens, components, or files, such as a sweep, a migration, or a run of similar edits. Capture a baseline first, then change one unit, check it, and only then move to the next. Use only when invoked by name, or when agent-flow reads it."
disable-model-invocation: true
license: MIT
metadata:
  upstream: "https://github.com/cursor/plugins/tree/main/pstack/skills/principle-sequence-verifiable-units"
---

# Check as you go

Break the work into small units that each end in a state you can check. Don't start the next unit until the current one passes.

- Capture a baseline before you change anything: screenshots of every state, or the current values.
- For each unit, start from a known-good state, make one change, and run the check. Then move on. Run the check even when a tool made the change.
- Deliver in the order that proves the work: the baseline before the change, and the removal before the reshape.
- Keep each unit small enough that a failure points at one cause.

The sign you skipped this: 30 screens changed at once, and a regression nobody can trace to one change.

---

Adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan (MIT).
