---
title: principle-prove-it-works
type: skill
level: 101
status: draft
hosts: all
skills: [principle-prove-it-works]
updated: 2026-12-11
---

# principle-prove-it-works

Makes an agent check the real artifact before it says the work is done. The agent runs the artifact, renders it, or reads the live value, instead of trusting a proxy.

## When to use it

Use it on every task. Its description tells the host to apply it after a task is complete and before the agent reports success. As a result, most hosts that load skills apply it without being asked. When you want a stricter check, you can also invoke it by name.

## How to invoke it

```text
Before you report back, apply principle-prove-it-works: render each changed frame,
check the fills against the Core library, and put the evidence in your report.
If you can't reach something, mark it unverified and say what would verify it.
```

## How it fits with patterns and plays

- It is the [Verification](../../patterns/verification.md) pattern written as instructions for an agent.
- It is the check that ends a [loop](../../patterns/loop.md), and it supplies the evidence a [goal](../../patterns/goal.md) needs.
- The [arena](../arena/README.md) skill applies it in its final phase.

## Files

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | The verification principle the agent follows |
| [LICENSE](LICENSE) | MIT license from the original author |

## Credit and license

Adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, under the MIT license in [LICENSE](LICENSE). This version covers rendered designs and hosts with no shell. In those cases, the strongest check may be a fresh screenshot or a property read on the live node. Its wording follows this playbook's glossary.
