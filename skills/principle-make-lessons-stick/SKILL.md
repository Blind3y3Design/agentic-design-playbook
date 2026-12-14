---
name: principle-make-lessons-stick
description: "Apply when you write the same instruction a second time, or the designer corrects the same thing twice. Fix it in structure, such as a component property, a token, a check, or a skill edit, instead of adding more instructions. Use only when invoked by name, or when agent-flow reads it."
disable-model-invocation: true
license: MIT
metadata:
  upstream: "https://github.com/cursor/plugins/tree/main/pstack/skills/principle-encode-lessons-in-structure"
---

# Make lessons stick

When the same correction comes up a second time, fix it in structure, not with another sentence of instructions.

- Look for a structural fix first: a component property that prevents the wrong choice, a token that replaces a typed value, a check that fails when the mistake happens, or an edit to the skill that should have caught it.
- Prove the fix works on the real mistake. Run the check on the frame where the mistake happened, and confirm it fails there.
- If the lesson needs judgment and can't be built into structure, make the instruction more prominent and add an example of the mistake.

When the fix is structural, use only the structural fix. The repeated instruction was the symptom.

---

Adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan (MIT).
