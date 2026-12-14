---
name: principle-redesign-from-first-principles
description: "Apply when a new requirement arrives for an existing flow, screen, or component. Redesign as if the requirement had been there from the start, instead of adding a banner, modal, or extra step on top. Use only when invoked by name, or when agent-flow reads it."
disable-model-invocation: true
license: MIT
metadata:
  upstream: "https://github.com/cursor/plugins/tree/main/pstack/skills/principle-redesign-from-first-principles"
---

# Redesign from first principles

When a new requirement arrives, don't bolt it onto the existing design. Redesign as if the requirement had been in the brief from the start.

- Look at every screen, state, and component the requirement touches before you change any of them.
- Ask: if we designed this from scratch with this requirement, what would we build?
- Carry the change through everything it touches: screens, states, annotations, specs, examples, and copy.
- Think through the whole redesign, then deliver it in steps.

The sign you skipped this: a banner, a modal, or an extra step that exists only because the requirement came late.

---

Adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan (MIT).
