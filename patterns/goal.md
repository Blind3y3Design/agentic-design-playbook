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

A goal is the completion condition that ends a [loop](loop.md), checked after each turn by a judge or by the agent doing the work.

## When to use it

- Long loops you don't want to supervise turn by turn.
- Work with an end state you can write as an observable fact, such as "all 14 checkout screens use color tokens from the Core library". Another example is "every component in the Forms page has hover, focus, disabled, and error variants".
- Work where you don't trust the agent to decide on its own that it has finished. Pair the goal with a separate judge.

## When not to use it

- **The end state is a matter of taste.** A judge can't decide "feels on brand". Write the criteria first, or use an [arena](arena.md) with a rubric.
- **Small tasks.** One prompt is cheaper.
- **The agent can't produce the evidence.** If the agent can't screenshot, measure, or list the result, the judge has nothing to read.

## How it works

After each turn, a judge or the agent doing the work checks the goal against the evidence. If the goal isn't met yet, the agent starts another turn.

Goal features differ most in who checks the goal:

- **A separate [judge](../GLOSSARY.md).** A different model reads the goal and the evidence. It returns met, not yet met, or impossible, with a reason the agent uses as guidance. The agent doing the work doesn't grade itself.
- **The agent doing the work.** The same agent checks its own evidence and declares the goal met. This check is faster and cheaper, but the agent grades its own work. For anything that matters, add a judge, as step 4 describes.

The host notes below say which one each host uses.

A judge can score only the evidence it can see. A judge built into a host's goal feature usually reads the conversation and doesn't open files itself. Ask the agent to show its evidence in every turn. The evidence can be the list, the measurement, or the screenshot.

### Writing a good goal

A goal stays reliable over many turns when it has four parts:

```text
<end state> verified by <evidence the agent will show>,
while keeping <constraints>.
Stop after <limit>. If blocked, report <what is blocking and what would unblock it>.
```

Here is a design example:

```text
All 14 frames on the Checkout page use fills from the Core color library,
verified by a per-frame list of every fill and its library token,
while keeping layout, copy, and component structure unchanged.
Stop after 20 turns. If a color has no matching token, stop and list those colors.
```

## How to run it

1. Write the goal with the four parts above.
2. Check that the agent has the tools to produce the evidence.
3. Decide on permissions. A goal keeps the agent working, but the goal doesn't approve actions for the agent. For an unattended goal, choose a mode that lets the agent act without asking each time.
4. Set the goal with the host's goal feature. If the host has none or the agent doing the work checks its own goal, add a judge. To add a judge, put the goal at the end of the task. Then ask the agent to start a read-only subagent after each round to score the evidence against the goal.
5. When the goal is met, [verify](verification.md) the real artifact. "Met" means that whoever checks the goal accepted the evidence. It doesn't mean that you've seen the result.

## Host notes

The table shows who checks the goal in each host.

| Host | Goal feature | Who checks the goal |
| --- | --- | --- |
| Claude Code, including Claude Desktop's Code tab | `/goal` | A separate judge |
| VS Code | "Advanced Autopilot" setting (experimental) | A separate judge |
| GitHub Copilot app and CLI | `/goal`, another name for `/autopilot` | The agent doing the work |
| Codex | `/goal` | The agent doing the work |

> **Host note: Claude Code, including Claude Desktop's Code tab.** `/goal <condition>` sets a goal, and the agent starts work right away. After each turn, a separate small, fast model reads the condition and the conversation and returns met, not yet met, or impossible. That model doesn't run commands or open files. The condition has to be provable from what the agent shows in the conversation. On its own, `/goal` shows the goal's status, and `/goal clear` removes the goal. The condition can be up to 4,000 characters. _Checked 2026-12. Source: [Keep Claude working toward a goal](https://code.claude.com/docs/en/goal)._

> **Host note: GitHub Copilot.** In the Copilot app and CLI, `/goal` is another name for `/autopilot`. It starts "Autopilot" mode with the goal. Copilot calls the goal an "objective". Copilot keeps working until it determines that the task is complete, so the agent doing the work checks its own goal. The docs describe no separate judge. Add `--max-ai-credits N` to cap spending, for example `/goal Apply Core tokens to every Checkout frame --max-ai-credits 5`. Copilot pauses at the cap until you raise it. `/goal on` and `/goal off` turn "Autopilot" on and off without setting a goal. In the composer, the app shows a goal indicator with the goal, its status, the turns, and the credits used. _Checked 2026-12. Sources: [Copilot CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference), [Using Autopilot mode](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/use-autopilot-mode), [app changelog](https://github.com/github/app/blob/main/changelog.md)._

> **Host note: VS Code.** VS Code has no `/goal` command. With the experimental "Advanced Autopilot" setting (`chat.autopilot.advanced.enabled`), a separate model checks progress against your original request after each turn. Write the goal into that request. _Checked 2026-12. Source: [Approvals](https://code.visualstudio.com/docs/agents/run/approvals)._

> **Host note: Codex.** `/goal` keeps a thread working toward an outcome within a token budget. You can pause, resume, or clear the goal. The agent doing the work checks its own goal. Before the agent marks the goal complete, its instructions require a "completion audit" that matches every requirement to current evidence. The agent marks the goal blocked only after the same blocker repeats for three turns in a row. The "completion audit" is strict, but the agent still grades its own work, so add a judge for anything that matters. OpenAI suggests this shape: `/goal <desired end state> verified by <specific evidence> while preserving <constraints>`. _Checked 2026-12. Sources: [Using Goals in Codex](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex), [Codex goal continuation instructions](https://github.com/openai/codex/blob/main/codex-rs/ext/goal/templates/goals/continuation.md)._

## Pitfalls

- **Vague goals.** "Looks good" or "is consistent" can't fail.
- **Goals the agent can meet with a proxy.** "The agent reports all tokens applied" is a proxy. Ask for the per-frame list.
- **No blocked condition.** Without one, the agent can loop on something it can never fix.
- **Constraints left out.** The agent may meet the goal by changing things you want to keep.
- **Trusting a self-checked goal.** In hosts where the agent doing the work checks its own goal, "met" is the agent's own verdict. Add a judge, and verify the artifact yourself.

## Related

- Glossary: [Goal, Loop, Judge](../GLOSSARY.md)
- Patterns: [Loop](loop.md), [Verification](verification.md), [Arena](arena.md)
- Skills: [principle-prove-it-works](../skills/principle-prove-it-works/README.md)

## Sources

- [Keep Claude working toward a goal](https://code.claude.com/docs/en/goal), Claude Code docs, checked 2026-12.
- [Copilot CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference), GitHub Docs, checked 2026-12.
- [GitHub Copilot app changelog](https://github.com/github/app/blob/main/changelog.md), checked 2026-12.
- [Approvals](https://code.visualstudio.com/docs/agents/run/approvals), VS Code docs, checked 2026-12.
- [Using Goals in Codex](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex), OpenAI Cookbook, checked 2026-12.
- [Codex goal continuation instructions](https://github.com/openai/codex/blob/main/codex-rs/ext/goal/templates/goals/continuation.md), Codex source, checked 2026-12.
