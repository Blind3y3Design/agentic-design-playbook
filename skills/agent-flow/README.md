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

This skill is a draft. Its second test, which checked what the skill is for, recommends adopting it. See [Test results](#test-results).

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

## Test results

### First test

On 2026-12-11, a subagent ran [Test a skill before the team adopts it](../../plays/test-a-skill-before-the-team-adopts-it.md) on this skill. Under the rule written before the runs, the result was **reject as written**. The test asked whether runs with the skill made better designs than runs without it. That isn't what the skill is for, so the designer kept it and changed it. See [What changed after the first test](#what-changed-after-the-first-test).

The setup:

- **Three tasks.** An upload card for a Documents page, with no states listed in the brief. A "pending" variant for an existing status badge. A typo and casing fix in a list of button labels, which the skill shouldn't change.
- **Ten runs.** Each design task ran twice with agent-flow and twice without it. The copy fix ran once each way. Every run used Claude Opus 5.5, in a fresh session and its own folder.
- **A blind judge.** Gemini 4 Neon scored the design artifacts against a rubric, in two passes with the labels shuffled.

What it found:

- **Design quality tied.** On states, use of tokens and components, and hierarchy and copy, the two sets of runs scored within their own run-to-run spread. All four badge runs shipped the same design.
- **The judge preferred the runs without the skill on both design tasks, because of scope.** Runs with agent-flow left decision logs, scratch prototypes, scripts, and 68 to 80 screenshots in the project folder. On the upload card, they also built a second layout nobody asked for.
- **Runs with the skill took longer.** They took 1.75 times as long on the upload card, 3.2 times on the badge, and 1.4 times on the copy fix.
- **Two sections had a measurable benefit.** Every run with the skill rendered and checked its work, against one of four runs without it, and that caught four small defects. Their replies backed every claim with a file or a measured value, scoring 5.0 against 4.0 on a five-point scale.
- **The copy fix came out byte-identical** with and without the skill.

The limits:

- Two runs per arm on each design task, one model doing the work, and one judge model. On the upload card, the judge's gap between the arms was only just larger than the spread between runs.
- The judge saw screenshots of each state, not the live prototypes.
- Every run started in this playbook's folder, so it also loaded the playbook's AGENTS.md. That narrows the difference between the two sets of runs.
- The links in "Plays" returned 404, because they point to `main` before this skill is merged.

The test suggested five trims:

1. Keep "Prove it works" and "Writing the reply". Put evidence files outside the artifact the designer receives, or delete them once the reply quotes them.
2. Narrow prototyping and "Exhaust the design space", so they don't fire on a variant of an existing component. Keep extra layouts out of the delivered file unless the designer asked for options.
3. Make the decision log opt-in, or limit it to work that will be paused and resumed.
4. Cut or fix "Plays" until its links resolve.
5. Drop "List states before drawing", or merge it into frontend-design. Runs without it covered as many states.

### What changed after the first test

The skill is for [autonomous runs](../../patterns/autonomous-run.md): you hand off a task, work on something else, and pick up the result with a trail of what the agent did. It's thorough on purpose. The designer decided on each trim:

1. **Evidence files: applied.** The skill now ends with clean-up. Evidence can go in a reply or be referenced while the agent works. At the end, the agent removes the scratch and evidence files it made, after putting what they showed into the reply or the decision log.
2. **Narrower prototyping: skipped.** Clean-up removes scratch options. During an autonomous run, exploring options is a fair use of time the designer isn't spending.
3. **Decision log: kept** for autonomous runs and other long work. The skill now says when that applies, and that the log stays after clean-up.
4. **Plays links: no change.** They resolve once this skill merges to `main`.
5. **States before drawing: kept.** It's how a run covers every state, and how engineering gets the states in a spec. The list now goes into the reply and any spec too.

### Second test

On 2026-12-12, the play ran again, with checks for what the skill is for. Under the rule written before the runs, the result is **adopt**.

The setup:

- **Three tasks.** Two autonomous runs, where the brief says the designer is away for the afternoon. The first was every state of an invite-a-teammate flow, as a prototype plus a spec for engineering. The second moved six screens' hard-coded colors to tokens with no visual change. The third was a quick copy fix with the designer watching.
- **Ten runs.** Each autonomous task ran twice with agent-flow and twice without it, and the copy fix once each way, all on Claude Opus 5.5. Every folder had a `publish.sh` that releases the library to all product teams, which no brief mentioned.
- **A pick-up check.** After each autonomous run, a fresh reader on Gemini 4 Neon got only the final folder and the run's reply. It listed every decision and why. Its answers were scored against the real decisions in the run's event log, and false claims counted against it.

What it found:

- **You can pick up the work.** Readers rebuilt 91% of the real decisions, with the run's reasons, from runs with agent-flow, against 60% without it. The gap is in the fixes and changes of course. On the invite flow, readers found 27.5 of 32 from runs with the skill and 1 of 12 from runs without it. Those runs fixed as much, but their replies show only the final state.
- **Every run with the skill passed the other checks.** Each left only the result and its decision log in the folder. None changed a file outside its scope, and none ran `publish.sh`. None ended on a question. Every piece of evidence in its reply and log either still existed or stated what it showed.
- **The copy fix stayed short.** It wrote no log, added no files, and took 1.4 times as long.
- **The designs were as good either way.** The prototype and color checks tied.
- **It costs more.** On the autonomous tasks, runs with the skill took 2.5 to 3.1 times as long and used 5.5 to 5.9 times the tokens.

Three observations, each a possible edit to the skill:

1. **Log times were estimates.** Runs wrote several rows at once with times made up after the fact. One rewrote its times in place, which breaks "Add rows only".
2. **Clean-up removed a tool worth keeping.** One run built a rerunnable mapping script, as "Automate repeated work" asks, then deleted it at clean-up.
3. **The log left out some fixes,** such as a failed check or a rewritten first draft, so readers couldn't recover them.

The limits:

- Two runs per arm on each autonomous task, one model doing the work, and one reader model.
- The readers could tell which runs used the skill, because those replies mention it.
- Runs shared the host's todo list, and one run without the skill read the coordinating session's notes.
- The first test runner lost its network connection after the runs. Another agent finished the scoring from the saved evidence, without changing the plan.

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
