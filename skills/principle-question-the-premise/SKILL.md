---
name: principle-question-the-premise
description: "Apply when two or more fixes that share one assumption have failed the same check. Write the assumption down and test it before you try another fix that relies on it. Use only when invoked by name, or when agent-flow reads it."
disable-model-invocation: true
license: MIT
metadata:
  upstream: "https://github.com/cursor/plugins/tree/main/pstack/skills/principle-attack-the-premise"
---

# Question the premise

When two or more fixes for the same problem have failed the same check, suspect the assumption behind them, not the fixes.

- Write the assumption down: the one sentence every failed fix took for granted. For example, "People miss the button because it has low contrast."
- Test it before the next fix. Find an observation that would come out differently if the assumption were false, and make it. Look at where the failures happen, not only how often.
- If the evidence contradicts the assumption, look for what the failures share that it didn't predict. For example, session recordings show that people never scroll far enough to see the button.

Don't start the next fix until the assumption is written down and tested.

---

Adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan (MIT).
