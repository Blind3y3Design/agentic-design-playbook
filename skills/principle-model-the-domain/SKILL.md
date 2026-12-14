---
name: principle-model-the-domain
description: "Apply when the same design decision shows up in many places, such as a color override on 30 instances or a spacing value typed by hand, or when two settings must always change together. Encode the decision once in the design system. Use only when invoked by name, or when agent-flow reads it."
disable-model-invocation: true
license: MIT
metadata:
  upstream: "https://github.com/cursor/plugins/tree/main/pstack/skills/principle-model-the-domain"
---

# Model the domain

The domain is the set of ideas a design works with, such as sizes, states, roles, and themes. Encode each decision about them once, in the system, instead of scattering it across frames and overrides. The right structure makes a wrong combination impossible to choose.

- Reach for a token instead of a typed value, a component property instead of a detached copy, a variant instead of a near-duplicate component, and a variable with light and dark values instead of two sets of styles.
- Set up properties so a wrong combination can't be chosen. If an icon-only button must have a tooltip, make the tooltip part of that variant, not a separate toggle.
- Don't force it. Keep a one-off as a one-off when it's local, clear, and unlikely to spread. Distrust a structure that adds layers without removing overrides or wrong combinations.

The sign you skipped this: a change that needs the same edit in many places, or two settings that must always change together.

---

Adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan (MIT).
