---
name: prototype
description: "Build a throwaway prototype to make one design decision: which layout, interaction, density, behavior, or timing. Explore variations side by side, verify each one on the real surface, and recommend a direction. Use whenever the designer asks to prototype, or when an open design decision can be settled by cheap experiments before the real build."
license: MIT
metadata:
  upstream: "https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/prototype.md"
---

# Prototype

**You own the design decision, not the code. The prototype is a throwaway instrument. The real build comes after it, as separate work.**

Speed over polish, code quality does not matter, no planning. The rigor is in picking the right design cheaply. Propose variations the designer didn't ask for, throw an approach away and try another.

1. Scope the decision the prototype exists to make: which layout, which interaction, which density, or for an empirical fork which behavior, timing, or approach. No decision means no prototype. Build the real thing directly instead.
2. Gather references when the design space is open. Search for prior art, summarize a moodboard of themes, palettes, and layouts, let the designer pick directions before building. Skip when the direction is set.
3. Build throwaway in an isolated scratch location, separate from production source. For a visual decision, vanilla HTML/CSS/JS or the lightest stack that renders the idea, CDN deps, a dev server with hot reload. For a behavioral or timing decision, the smallest script that exercises the question. No production framework, no tests, no abstractions. In a host without a file system, such as a design tool, use a scratch page or a separate file, and the host's own prototyping.
4. When comparing alternatives, build two or three competing variants behind one switcher (buttons or a keypress), each variant labeled. In a design tool, place them as labeled frames side by side. Comparing working variants side by side before committing is what makes exploring the design space cheap.
5. Verify on the matching surface. For a visual decision, screenshot each variant with the host's browser or screenshot tool and drive the interaction. For a behavioral or timing decision, observe the thing you are deciding by logging the timing, printing the result, or watching the render. The observation is the test here, not an assertion.
6. Present alternatives, tradeoffs, and a recommendation. What you deliver is the decision plus the throwaway artifact, not shippable code. Hand the chosen direction to the real build.

**Reply:** the variants explored, the evidence (screenshots for a visual decision, the observed result or timing for a behavioral one), tradeoffs, your recommendation, and the scratch location. Say plainly that the prototype is throwaway.

---

Adapted from the prototype playbook in [pstack](https://github.com/cursor/plugins/tree/main/pstack)'s poteto-mode by Lauren Tan (MIT).
