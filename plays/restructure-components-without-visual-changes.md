---
title: Restructure components without visual changes
type: play
level: intermediate
status: draft
hosts: all
skills: [principle-check-as-you-go, principle-subtract-before-you-add, principle-model-the-domain, principle-separate-before-sharing, principle-prove-it-works]
updated: 2026-12-11
---

# Restructure components without visual changes

Clean up how a component or a library is built while every state looks exactly as it did before. That covers its variants, properties, layers, and nesting. You end up with a simpler component, a baseline that proves nothing moved, and a list of what changed.

## Use this play when

- "The Button has 48 variants, and nobody can find the right one."
- "We're rebuilding the Card in the new library, and it has to look identical."
- "Half the instances in this file are detached. Swap them back without anything shifting."

## You need

- The component or library, and the two or three files that use it most.
- A branch, a duplicate file, or a scratch page to work in.
- A way for the agent to see rendered results, such as screenshots of the canvas, or a browser for components in code. See [Verification](../patterns/verification.md).
- For many components at once, a host that can start subagents.
- Optional skills: [principle-check-as-you-go](../skills/principle-check-as-you-go/README.md), [principle-subtract-before-you-add](../skills/principle-subtract-before-you-add/README.md), [principle-model-the-domain](../skills/principle-model-the-domain/README.md), [principle-separate-before-sharing](../skills/principle-separate-before-sharing/README.md), and [principle-prove-it-works](../skills/principle-prove-it-works/README.md). The [agent-flow](../skills/agent-flow/README.md) skill follows this play when a task matches it.

## Steps

### 1. Capture the baseline

Before anything changes, have the agent capture every state of the component. Capture each variant and each property combination in use, at each size that matters, with real content. Add screenshots of two or three real screens that use the component. Name each image after the state it shows, and store the set where nobody edits it. Without a baseline, you can't claim that nothing moved.

### 2. Set the rules

Tell the agent the three things it must not do:

- Change the baseline.
- Change the comparison so that it passes.
- Change how anything looks to make a comparison pass.

If the baseline itself looks wrong, the agent stops and tells you. A visual fix is a separate change, made after this one.

### 3. Name the target structure

Ask the agent to describe the structure it would build today: the properties, the variants, the nesting, and the tokens. Each decision that repeats becomes one token or one property. Approve the target before anything moves.

### 4. Subtract first

Remove what's unused before you reshape anything. Remove unused variants, hidden layers, detached copies, and dead pages. Then compare against the baseline again.

### 5. Change one unit at a time

Change one component or one group of variants, and compare it with its baseline before you start the next. Any difference is a failure, however small. The agent finds the cause instead of judging the difference close enough. This is a [loop](../patterns/loop.md) with a strict check.

For a whole library, run a [swarm](../patterns/swarm.md). Give each agent one component, in its own branch or page. Restructure shared parts, such as icons and base tokens, first, before the swarm starts.

### 6. Swap instances, then delete the old component

Swap every instance to the new structure. Check that overrides survived the swap, such as text, icons, and hidden layers. Delete the old component in the same change, so nobody keeps using it.

### 7. Verify the real artifact

Capture the same states again and compare each one with its baseline. For components in code, an image comparison reports zero changed pixels. On a canvas, the agent places the old and new screenshots side by side or overlays them, and names any difference. Then open two real screens yourself. See [Verification](../patterns/verification.md).

## What good looks like

- Every state matches its baseline, and the comparison is in the report.
- The component has fewer variants, properties, or layers than before.
- No instance still points to the old component.
- The report lists each component and its comparison result, where the baseline lives, and what's left.

## Host notes

> **Host note: Figma.** An agent in another host can take screenshots of the canvas through Figma's MCP server, so it can capture the baseline and compare against it. Whether the Figma agent can compare its own results is unverified. _Checked 2026-12. Source: [The Figma canvas is now open to agents](https://www.figma.com/blog/the-figma-canvas-is-now-open-to-agents/)._

## Pitfalls

- **Editing the baseline.** A comparison against a changed baseline proves nothing. Store the baseline where the agent can't write.
- **"Close enough."** A one-pixel shift in a button moves every layout that uses it. Treat any difference as a failure until someone explains it.
- **A visual fix in the same change.** When you spot something to improve, note it. Make the fix after the restructure, against a new baseline.
- **Lost overrides.** Swapping an instance can reset its text or icon. Compare real screens, not only the component page.
- **Shared parts last.** If agents restructure the cards before the shared icon set, every card changes twice.

## Related

- Patterns: [Loop](../patterns/loop.md), [Swarm](../patterns/swarm.md), [Verification](../patterns/verification.md)
- Skills: [principle-check-as-you-go](../skills/principle-check-as-you-go/README.md), [principle-subtract-before-you-add](../skills/principle-subtract-before-you-add/README.md), [principle-model-the-domain](../skills/principle-model-the-domain/README.md), [principle-separate-before-sharing](../skills/principle-separate-before-sharing/README.md), [principle-prove-it-works](../skills/principle-prove-it-works/README.md)
- Other plays: [Explain how a flow or library works](explain-how-a-flow-or-library-works.md), to understand the library before you change it

## Sources

- [Visual parity](https://github.com/cursor/plugins/blob/69cc6836c79e0fe9ec02748f638d76b2caf0f554/pstack/skills/poteto-mode/playbooks/visual-parity.md) and [Refactoring](https://github.com/cursor/plugins/blob/69cc6836c79e0fe9ec02748f638d76b2caf0f554/pstack/skills/poteto-mode/playbooks/refactoring.md), procedures in pstack's poteto-mode by Lauren Tan, checked 2026-12.
