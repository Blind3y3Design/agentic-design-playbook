---
title: agent-flow
type: skill
level: deep-dive
status: draft
hosts: [vs-code, github-copilot-app, claude-desktop, codex]
skills: [agent-flow]
updated: 2026-12-14
---

# agent-flow

Makes an agent carry out an [autonomous run](../../patterns/autonomous-run.md) in the team's [working style](../../GLOSSARY.md#working-styles). You hand off a task and work on something else. The agent follows [standing rules](../../GLOSSARY.md#working-styles), applies [principles](#principles) when their situations come up, follows a matching [play](../../plays/README.md), and acts without asking on work it can undo. It records each decision and its evidence, cleans up after itself, and ends with a reply you can pick the work up from.

## When to use it

- You want to hand an agent a task and do other work in the meantime, such as a sweep across a library, the states of a whole flow, or a set of prototype directions. When you come back, you want a trail of what the agent decided, why, and the evidence.
- You already run agents on longer work. If you're new to agents, start with [Agentic workflows 101](../../fundamentals/agentic-workflows-101.md). A skill for beginners is planned in [issue #1](https://github.com/Blind3y3Design/agentic-design-playbook/issues/1).
- Your host reads skill folders and can start subagents. The skill routes to other skills, starts subagents, and runs long loops. The [capability matrix](../../hosts/README.md#capability-matrix) shows which hosts can.

It isn't meant to make a better artifact than a session you watch. It's thorough on purpose, because its value is the time you get back and the trail you come back to.

The skill loads only when you invoke it by name. It never runs in a session that didn't ask for it, so designers who don't want it never see it.

## How to invoke it

Invoke it at the start of a task, with the goal, the artifacts, and any session override:

```text
/agent-flow Clean up the Button component in the Core library.
Remove unused variants, and keep every remaining state looking the same.
Library file: <link>. Work in a branch. I'm stepping away for an hour, so keep going.
```

The agent takes these steps:

1. Restates the goal and the smallest change that meets it.
2. Checks for a matching play. For this request, it follows [Restructure components without visual changes](../../plays/restructure-components-without-visual-changes.md).
3. Applies the standing rules as situations come up, and reads each principle's skill before it applies it.
4. Keeps a [decision log](../../GLOSSARY.md#working-styles), because you've stepped away.
5. Pauses only before work it can't undo, or that others build on right away, such as publishing the library.
6. Cleans up. It removes the screenshots, scripts, and scratch files it made, after putting what they showed into the reply or the log.
7. Replies with the goal, what changed, each decision and its evidence, what it checked, what it removed, and what's open.

### Steer with principle names

Once the skill is loaded, a principle's name is a short way to steer. The agent has already read the rule, so the name carries all of it:

- "Smallest change. Reuse the Secondary variant instead of adding one."
- "Show, don't ask. Build both layouts and show me."
- "Prove it works. Screenshot every state at 390 px."

## How it fits with patterns and plays

- **Patterns.** It runs the [autonomous run](../../patterns/autonomous-run.md) pattern from hand-off to pick-up. Its standing rules route work to other patterns: several directions to a [fan-out](../../patterns/fan-out.md), many similar screens to a [swarm](../../patterns/swarm.md), and directions to compare and combine to an [arena](../../patterns/arena.md). A design to stress-test goes to a [review](../../patterns/review.md). Every task ends in [verification](../../patterns/verification.md).
- **Plays.** Before it plans, the agent checks for a play that fits the task. It doesn't route every task to a play. When none fits, the standing rules and principles are enough.
- **Other skills.** It hands work to [prototype](../prototype/README.md), [arena](../arena/README.md), [adversarial-design-review](../adversarial-design-review/README.md), [unslop](../unslop/README.md), [frontend-design](../frontend-design/README.md), [technical-writing](../technical-writing/README.md), and [domain-modeling](../domain-modeling/README.md).

### Principles

Each principle is a separate skill. You can invoke one on its own, and each can grow without changing agent-flow.

| Principle | Applies when | Skill |
| --- | --- | --- |
| Experience first | Scope or product tradeoffs | [principle-experience-first](../principle-experience-first/README.md) |
| Exhaust the design space | A new interaction with no precedent in the product | [principle-exhaust-the-design-space](../principle-exhaust-the-design-space/README.md) |
| Smallest change | Sizing a change, or tempted to add a component, variant, or property | [principle-smallest-change](../principle-smallest-change/README.md) |
| Subtract before you add | Adding to a file, flow, or library | [principle-subtract-before-you-add](../principle-subtract-before-you-add/README.md) |
| Redesign from first principles | A new requirement for an existing flow | [principle-redesign-from-first-principles](../principle-redesign-from-first-principles/README.md) |
| Question the premise | Two or more fixes for the same problem have failed | [principle-question-the-premise](../principle-question-the-premise/README.md) |
| Automate repeated work | Work you would otherwise repeat by hand | [principle-automate-repeated-work](../principle-automate-repeated-work/README.md) |
| Model the domain | The same decision shows up in many places | [principle-model-the-domain](../principle-model-the-domain/README.md) |
| Separate before sharing | Several agents work in one file | [principle-separate-before-sharing](../principle-separate-before-sharing/README.md) |
| Prove it works | Before reporting done | [principle-prove-it-works](../principle-prove-it-works/README.md) |
| Check as you go | A sweep across many screens or components | [principle-check-as-you-go](../principle-check-as-you-go/README.md) |
| Show, don't ask | Tempted to ask about work you can undo | [principle-show-dont-ask](../principle-show-dont-ask/README.md) |
| Make lessons stick | The same correction comes up a second time | [principle-make-lessons-stick](../principle-make-lessons-stick/README.md) |

## Host notes

> **Host note: Codex.** Codex ignores `disable-model-invocation`, so the `agents/openai.yaml` file in this folder and in each principle's folder keeps them to by-name only. In Codex, invoke the skill as `$agent-flow`. _Checked 2026-12. Source: [Codex `openai.yaml` reference](https://github.com/openai/codex/blob/d5532b08a11d1af132be7c9e268511aac65172a8/codex-rs/skills/src/assets/samples/skill-creator/references/openai_yaml.md)._

## Files

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | Standing rules, the principle index, plays, autonomy, the reply, the decision log, and rules for subagents |
| [agents/openai.yaml](agents/openai.yaml) | Keeps the skill to by-name only in Codex |
| [LICENSE](LICENSE) | MIT license from the original author |

Install agent-flow in the same skills folder as the skills it names. It looks for each one at `../<name>/SKILL.md` from its own `SKILL.md`, and gives subagents absolute paths, because their working folder differs. A skill installed anywhere else is invisible to it. Install these together:

- agent-flow and the 13 principle skills in the table above
- the skills it hands work to: prototype, arena, adversarial-design-review, unslop, frontend-design, technical-writing, and domain-modeling

## Credit and license

Adapted from poteto-mode, part of [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, under the MIT license in [LICENSE](LICENSE). You don't need pstack's guide to use it. These are the changes from the original:

- It keeps four sections and rewrites them for design work: the standing rules, the principles, autonomy, and the reply. The rules for subagents come from poteto-mode's `worker.md`.
- It has no router and no procedures. A short "Plays" section points to the playbook's plays instead.
- Its principles are renamed for designers, with design examples. Four principles about code only are left out, and six wait until a failure shows they're needed.
- It names no models. Model advice is in [Choosing a model](../../fundamentals/choosing-a-model.md).
- Posting comments, updating tickets, and calling MCP servers proceed without asking, because the designer invoked the skill. Publishing, merging, deleting what others use, marking a design ready for development, team chat, and anything sent outside the team still need a pause.
- It keeps its own decision log format, in place of pstack's show-me-your-work skill, and adds a clean-up step at the end of every task.
- It states its purpose: autonomous runs, as in pstack's "Autonomous run" procedure, with a reply the designer can pick up from.
- Its wording follows this playbook's glossary, for example "designer", "standing rule", and "decision log".

The reasoning behind each change is in the proposal in [inbox/](../../inbox/2026-12-11-poteto-mode-for-design.md).
