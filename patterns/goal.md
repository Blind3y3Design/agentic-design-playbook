---
title: Goal
type: pattern
level: intermediate
status: draft
hosts: all
skills: [principle-prove-it-works]
updated: 2026-12-11
---

# Goal

A goal is the completion condition that ends a [loop](loop.md), checked by a judge after each turn.

## When to use it

- Long loops you don't want to supervise turn by turn.
- Work with an end state you can state as an observable fact: "all 14 checkout screens use color tokens from the Core library", or "every component in the Forms page has hover, focus, disabled, and error variants".
- Work where you don't trust the agent to decide on its own that it has finished.

## When not to use it

- **The end state is a matter of taste.** A judge can't decide "feels on brand". Write the criteria first, or use an [arena](arena.md) with a rubric.
- **Small tasks.** One prompt is cheaper.
- **The agent can't produce the evidence.** If the agent can't screenshot, measure, or list the result, the judge has nothing to read.

## How it works

After each turn, a [judge](../GLOSSARY.md) reads the goal and the evidence and returns one of three verdicts: met, not yet met, or impossible. If it isn't met yet, the agent starts another turn and uses the judge's reason as guidance. The judge is a separate model with fresh eyes, so the agent doing the work isn't grading itself.

A judge can only score evidence it can see. A judge built into a host's goal feature usually reads the conversation and doesn't open files itself. Ask the agent to show its evidence, such as the list, the measurement, or the screenshot, in every turn.

Not every host's goal feature has a separate judge. In some, the agent doing the work decides for itself when the goal is met. Check the host notes below. Where there's no separate judge, add one yourself (step 4).

### Writing a good goal

A goal holds up over many turns when it has four parts:

```text
<end state> verified by <evidence the agent will show>,
while keeping <constraints>.
Stop after <limit>. If blocked, report <what is blocking and what would unblock it>.
```

A design example:

```text
All 14 frames on the Checkout page use fills from the Core color library,
verified by a per-frame list of every fill and its library token,
while keeping layout, copy, and component structure unchanged.
Stop after 20 turns. If a color has no matching token, stop and list those colors.
```

## How to run it

1. Write the goal using the four parts above.
2. Check that the agent has the tools to produce the evidence.
3. Decide on permissions. A goal keeps the agent working, but it doesn't approve actions for it, so an unattended goal needs a mode that lets the agent act without asking each time.
4. Set the goal with the host's goal feature. If the host has none, or its goal feature has no separate judge, put the goal at the end of the task and ask the agent to start a read-only subagent after each round to score the evidence against the goal.
5. When the goal is met, [verify](verification.md) the real artifact. "Met" means the judge accepted the evidence in the conversation, not that you've seen the result.

## Host notes

> **Host note: Claude Code, including Claude Desktop's Code tab.** `/goal <condition>` sets a goal and starts working right away. After each turn, a separate small, fast model reads the condition and the conversation and returns met, not yet met, or impossible. It doesn't run commands or open files, so the condition has to be provable from the agent's own output. `/goal` on its own shows the goal's status, and `/goal clear` removes it. The condition can be up to 4,000 characters. _Checked 2026-12. Source: [Keep Claude working toward a goal](https://code.claude.com/docs/en/goal)._

> **Host note: GitHub Copilot app.** `/goal` sets a goal for Autopilot, and a goal indicator in the composer shows its status, turns, and credits used. Copilot CLI treats `/goal` as another name for `/autopilot`. Neither documents a separate judge, so add one. _Checked 2026-12. Sources: [app changelog](https://github.com/github/app/blob/main/changelog.md) v1.1.15, [Copilot CLI autopilot](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/use-autopilot-mode)._

> **Host note: VS Code.** There is no `/goal`. With the experimental Advanced Autopilot setting (`chat.autopilot.advanced.enabled`), a separate model checks progress against your original request after each turn, so write the goal into that request. _Checked 2026-12. Source: [Approvals](https://code.visualstudio.com/docs/agents/run/approvals)._

> **Host note: Codex.** `/goal` keeps a thread working toward an outcome within a budget, and the goal can be paused, resumed, or cleared. The agent doing the work decides for itself when the goal is complete, so add a judge for anything that matters. OpenAI suggests this shape: `/goal <desired end state> verified by <specific evidence> while preserving <constraints>`. _Checked 2026-12. Sources: [Using Goals in Codex](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex), [Codex source](https://github.com/openai/codex)._

## Pitfalls

- **Vague goals.** "Looks good" or "is consistent" can't fail.
- **Goals the agent can meet with a proxy.** "The agent reports all tokens applied" is a proxy. Ask for the per-frame list.
- **No blocked condition.** Without one, the agent can loop on something it will never be able to fix.
- **Constraints left out.** The agent may meet the goal by changing things you wanted kept.

## Related

- Glossary: [Goal, Loop, Judge](../GLOSSARY.md)
- Patterns: [Loop](loop.md), [Verification](verification.md), [Arena](arena.md)
- Skills: [principle-prove-it-works](../skills/principle-prove-it-works/README.md)

## Sources

- [Keep Claude working toward a goal](https://code.claude.com/docs/en/goal), Claude Code docs, checked 2026-12.
- [GitHub Copilot app changelog](https://github.com/github/app/blob/main/changelog.md), checked 2026-12.
- [Approvals](https://code.visualstudio.com/docs/agents/run/approvals), VS Code docs, checked 2026-12.
- [Using Goals in Codex](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex), OpenAI Cookbook, checked 2026-12.
