---
title: Verification
type: pattern
level: 101
status: draft
hosts: all
skills: [principle-prove-it-works]
updated: 2026-12-11
---

# Verification

Verification is checking the real artifact directly, by rendering it, running it, or reading the live value.

## When to use it

Verify the artifact every time an agent says it has finished. Agents report success with confidence. That report is a [proxy](../GLOSSARY.md), not evidence.

## When not to use it

Never skip verification. Scale it to the risk instead. A rough exploration needs a quick look. Anything that ships needs a scripted or repeatable check.

## How it works

Each proxy below has a direct check that replaces it.

| Proxy | Check the real artifact instead |
| --- | --- |
| "The button now uses the primary token." | Inspect the button's fill in the file. |
| A screenshot from earlier in the session | Take a fresh screenshot of the current frame. |
| "The prototype builds without errors." | Open the prototype and click through every path. |
| A subagent's summary of its changes | Open the files or frames it changed. |
| "All strings fit their limits." | Read the length of each string. |

When a check fails, suspect the check first. A stale screenshot or the wrong frame is a more common cause than a broken artifact.

## How to run it

1. **Before the work starts, decide how you'll check.** Put the check in the task.
2. **Prefer checks you can run again.** Examples include a script, a contrast tool, a fresh screenshot, and a property read on the live node. A check that someone else can repeat is stronger than one person's look.
3. **Ask the agent to verify and to show its evidence in its report.**
4. **For anything that matters, look at the real thing yourself.**
5. **When nothing can reach the real artifact, say so.** Mark the result as unverified, and name the step that would verify it.

## Host notes

> **Host note: VS Code.** Built-in browser tools let the agent open a page, take a screenshot, and click elements. **Add to Chat > Comment on Elements** sends an element's HTML, CSS, and a screenshot to the agent. _Checked 2026-12. Source: [Browser tools](https://code.visualstudio.com/docs/agents/run/browser-tools)._

> **Host note: GitHub Copilot app.** The agent can drive an integrated browser to click, type, and take screenshots. _Checked 2026-12. Source: [Browser use](https://docs.github.com/en/copilot/how-tos/github-copilot-app/browser-use)._

> **Host note: Claude Desktop.** The **Code** tab's **Preview** pane runs the prototype, and the agent checks its changes there automatically. Cowork has a built-in browser. _Checked 2026-12. Sources: [Use Claude Code Desktop](https://code.claude.com/docs/en/desktop), [Built-in browser](https://claude.com/docs/cowork/built-in-browser.md)._

> **Host note: Figma.** An agent in another host can take a screenshot of the canvas through Figma's MCP server and check its own changes. Whether the Figma agent and Figma Make look at their own results is unverified. Check the canvas or the preview yourself. _Checked 2026-12. Source: [The Figma canvas is now open to agents](https://www.figma.com/blog/the-figma-canvas-is-now-open-to-agents/)._

## Pitfalls

- **Static frames can't prove behavior.** A frame can't show keyboard order, what a screen reader announces, or what happens on a slow network. Test a prototype or a build for those.
- **Accessibility claims from a screenshot.** You can measure contrast from a frame. You can't measure focus order or announcements from one.
- **Trusting cached results.** File timestamps and earlier screenshots look current when they aren't.

## Related

- Glossary: [Verification, Proxy](../GLOSSARY.md)
- Patterns: [Loop](loop.md), [Goal](goal.md), [Arena](arena.md)
- Skills: [principle-prove-it-works](../skills/principle-prove-it-works/README.md), [adversarial-design-review](../skills/adversarial-design-review/README.md)
