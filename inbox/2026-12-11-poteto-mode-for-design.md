# Adapting poteto-mode for design work

This is a proposal for you to decide on. It reads [poteto-mode](https://github.com/cursor/plugins/blob/69cc6836c79e0fe9ec02748f638d76b2caf0f554/pstack/skills/poteto-mode/SKILL.md), a skill in Lauren Tan's [pstack](https://github.com/cursor/plugins/tree/69cc6836c79e0fe9ec02748f638d76b2caf0f554/pstack), and sets out what a design team could take from it. The designer decided on it on 2026-12-11. See [Decisions](#decisions).

Source read: `cursor/plugins` at commit `69cc683`, on 2026-12-11. poteto-mode's `SKILL.md` last changed on 2026-11-19.

## Decisions

The designer answered open questions 1 to 7 on 2026-12-11. The skill is drafted in [skills/agent-flow/](../skills/agent-flow/README.md). This proposal stays in the inbox as the record of the reasoning. The sections after this one are the original proposal. Its draft skill text uses the placeholder name `design-mode` and inlines the principles. The decisions below replaced both.

| Question | Decision | What changed |
| --- | --- | --- |
| 1. Scope | No full router. Refer to the design plays | agent-flow has a "Plays" section that points to the play that fits a task |
| 2. Team or personal | One team skill, for designers who already work with agents | A beginner skill that suggests next steps is planned in [issue #1](https://github.com/Blind3y3Design/agentic-design-playbook/issues/1) |
| 3. Terms to settle | Settled with domain-modeling | Working style, standing rule, principle, and decision log are in the [glossary](../GLOSSARY.md#working-styles). The skill is named `agent-flow` |
| 4. Principle names | Rename them for designers. Keep Exhaust the design space, Redesign from first principles, and Model the domain | See the principle table in [agent-flow](../skills/agent-flow/README.md#principles) |
| 5. Inline or separate | Separate | Each principle is its own `principle-` skill, read by agent-flow from the same skills folder |
| 6. Skill or instructions file | A skill. It shouldn't run in every session | Autonomy and Writing the reply stay in the skill, which loads by name only |
| 7. What an agent may do that others see | Posting comments, updating tickets, and calling MCP servers proceed once the designer has invoked the skill | Posting in team chat and sending anything outside the team still pause |
| 8. How to test it | Run on 2026-12-11 with [Test a skill before the team adopts it](../plays/test-a-skill-before-the-team-adopts-it.md) | The first test compared design quality and returned "reject as written". The designer kept the skill for [autonomous runs](../patterns/autonomous-run.md). A second test checked the trail and recommends adopting it. See the [test results](../skills/agent-flow/README.md#test-results) |

The rest of the proposal went to these pages:

- The four procedures marked "Could become a play" are now plays: [Restructure components without visual changes](../plays/restructure-components-without-visual-changes.md), [Explain how a flow or library works](../plays/explain-how-a-flow-or-library-works.md), [Pause and resume long work](../plays/pause-and-resume-long-work.md), and [Test a skill before the team adopts it](../plays/test-a-skill-before-the-team-adopts-it.md).
- "Authoring a skill" is now a fundamental: [Authoring a skill](../fundamentals/authoring-a-skill.md).
- What a prompt carries, steering with principle names, and `reframe` and `sharpen` are in the outline of [Context and prompting](../fundamentals/context-and-prompting.md).
- `show-me-your-work` became agent-flow's decision log, and step 5 of the [Loop](../patterns/loop.md) pattern.
- `reflect` and `correct` became "Grow it from real corrections" in [Authoring a skill](../fundamentals/authoring-a-skill.md), and [principle-make-lessons-stick](../skills/principle-make-lessons-stick/README.md).
- The autonomy split is in the outline of [Permissions and safety](../fundamentals/permissions-and-safety.md). Model advice is in [Choosing a model](../fundamentals/choosing-a-model.md).

## Recommendation

Don't adapt poteto-mode whole. Adapt the four sections you flagged, plus its rules for subagents, as one skill.

- **Keep the four sections.** "Non-negotiables", Principles, Autonomy, and Writing the reply keep their structure. About half of their rules need design examples in place of code ones.
- **Drop the rest.** The router, its 22 procedures, the model table, and the scripts are built for one engineer shipping code in one host. This playbook's plays already do the router's job for design.
- **Reuse what's here.** Five pstack skills are already in this playbook: arena, unslop, technical-writing, principle-prove-it-works, and prototype. Prototype came from poteto-mode's own prototype procedure. The new skill routes to all five.
- **Keep it to one file.** The [draft below](#draft-skill-text) is about 90 lines. The principles are short enough to inline, so one read loads the whole style.
- **Run it outside Figma.** The skill needs a host that reads skill folders and starts subagents. See [Hosts](#hosts).

## What poteto-mode is

poteto-mode is one engineer's working style, written as a skill. "poteto" is the author's handle. You invoke it by name at the start of a task. It then picks a procedure for the task, loads the skills that procedure calls for, and holds the agent to a set of standing rules until the task ends.

It has seven parts.

| Part | What it does | Size |
| --- | --- | --- |
| "Non-negotiables" | Rules in the form "situation → action", such as "Prose → unslop" | 11 bullets |
| Principles | An index of 24 principles. Each principle is its own skill and says when it applies | 9 to 21 lines per principle |
| Autonomy | What the agent does without asking, and what it always stops for | 4 rules |
| Subagents | Which model runs each role, and when to start a fresh subagent | 6 paragraphs and 3 bullets, with model IDs specific to Cursor |
| Writing the reply | How the agent's final message reads | 4 sentences |
| Playbooks | 22 procedures, one per kind of task, such as Bug fix and Prototype. The agent copies the matching one into its todo list | 8 to 25 lines each |
| `worker.md` | 9 rules that every subagent reads before anything else | 11 lines |

It also ships scripts that watch pull requests and clean up git worktrees.

### Why it works

Five mechanisms do most of the work. They're worth copying even where the content isn't.

1. **Every rule starts with a situation the agent can spot.** An agent can't act on "be careful with copy". It can act on "UI copy → unslop". The arrow makes the trigger explicit.
2. **The reply names each principle that changed a decision.** The agent says which choice the principle changed, not only that it applied. A principle named with no decision behind it shows that the agent didn't apply it. The names also give you short steering phrases. "Subtract before you add" points at a whole rule the agent has already read.
3. **It loads only when invoked by name.** Its frontmatter sets `disable-model-invocation: true`, so a quick question doesn't pull in the whole style.
4. **Subagents get the rules in their brief.** poteto-mode's rules load only from a slash command, so a subagent never sees them unless its brief points to them. Every brief opens with "Read `worker.md` before anything else."
5. **It's personal, and it grows slowly.** The pstack guide says to start smaller than you think, and to add a rule when the same failure shows up twice. pstack ships `/automate-me` to draft your own mode from your chat history.

### Words it uses differently

poteto-mode doesn't follow this playbook's glossary. Read its terms this way.

| poteto-mode says | This playbook says |
| --- | --- |
| "operator", "the human", and "the user", for the person directing agents | Designer |
| "the user" in Experience First, for whoever consumes the work | User, meaning the end user |
| "worker", `poteto-agent` | Subagent |
| "harness" | Host |
| "playbooks" | Close to plays: a procedure for one kind of job |
| "exit condition", "predicate" | Goal |
| The `swarm` skill | Both fan-out and swarm. It covers parallel coverage, races, and exploration |
| The `interrogate` skill | Close to review, and to adversarial-design-review. It keeps only findings that a run proves |
| "mode", "principle", "non-negotiable" | Working style, principle, and standing rule, settled on 2026-12-11. See [Decisions](#decisions) |

## What to keep, adapt, or drop

| Section | Verdict | Why |
| --- | --- | --- |
| "Non-negotiables" | Adapt | The format carries over. Rules about code and pull requests drop, and design rules take their place |
| Principles | Adapt | 10 keep their meaning, 10 need design examples, and 4 are about code only. The draft starts with 13 |
| Autonomy | Keep, with edits | The four rules and the split between work you can undo and work you can't carry over. The examples change, two permissions move behind a pause, and one new test is added |
| Writing the reply | Keep, with edits | Two of the four sentences change: lead with what changed in the design, and use the playbook's evidence words |
| Subagents | Adapt | Keep three rules. Drop the model table, which names model IDs that go stale within months |
| Playbooks, the router | Drop | Plays do this job for design. A few procedures could become plays later |
| `worker.md` | Adapt | Fold it into the skill as a "Rules for subagents" section |
| Scripts | Drop | They watch pull requests and clean up git worktrees |

### "Non-negotiables"

| poteto-mode rule | Design version | Verdict |
| --- | --- | --- |
| "First message → restate the user's goal and the smallest change that meets it, then proceed" | The same, with "designer" for "user" | Keep |
| "Starting any agent → the first line of its kickoff is Read worker.md" | Starting a subagent → open its brief with the rules for subagents | Adapt |
| "A fork you could settle by running something → prototype it" | A choice you could settle by building it → prototype | Keep |
| "Code → name the data shape first" | A screen or flow → list its states and content before you draw | Adapt |
| "Fan-out → swarm. Bakeoff → arena. Contested design → interrogate" | Several directions → fan-out. Many similar screens → swarm. Directions to compare and combine → arena. A design to stress-test → adversarial-design-review | Adapt |
| "Across a function boundary → architect" | None | Drop |
| "Prose → unslop. Docs, PR descriptions, commit messages → technical-writing" | Adds UI copy → unslop and frontend-design, as this playbook's AGENTS.md already does | Adapt |
| "Before commit → /deslop. Before review → no-comments" | None. Both clean up code | Drop |
| "Shipping UI / IDE / CLI → control-ui or control-cli" | Before you report done → principle-prove-it-works | Adapt |
| "A number you measured → benchmark-checklist" | None in the draft. See Explain the Number under principles | Drop |
| "PR status → the Babysit playbook. Landing a green stack → Shipping" | None | Drop |
| "Bot review comments → judge each on its merits" | Findings from a judge, a checker, or another agent → weigh each on its merits | Adapt |
| "Long or unattended work → show-me-your-work" | Long or unattended work → keep a decision log, one row per decision | Adapt |
| None | A new term, or a term used two ways → domain-modeling | New |

The draft also moves the rule about naming principles from "Non-negotiables" to Writing the reply, because it describes the reply.

### Principles

pstack has 24 principles. The draft inlines 13 of them as two or three lines each, and turns one more into a standing rule. Six wait until a failure shows they're needed. Four are about code only.

**In the draft**

| pstack name | Verdict | When it applies in design work |
| --- | --- | --- |
| Experience First | Keep | Scope or product tradeoffs |
| Exhaust the Design Space | Keep | A new interaction with no precedent in the product |
| Laziness Protocol | Adapt, renamed Smallest Change | Sizing a change, or tempted to add a component, variant, or property |
| Subtract Before You Add | Keep | Adding to a file, flow, or library |
| Redesign from First Principles | Keep | A new requirement for an existing flow |
| Attack the Premise | Keep | Two or more fixes for the same problem have failed |
| Build the Lever | Adapt | Work you would otherwise repeat by hand across many frames |
| Model the Domain | Adapt | One decision repeated in many places, such as a color override on 30 instances |
| Separate Before Serializing Shared State | Adapt, renamed Separate Before Sharing | Several agents working in one file |
| Prove It Works | Keep | Before reporting done. Already the principle-prove-it-works skill |
| Sequence Work into Verifiable Units | Keep | A sweep across many screens or components |
| Never Block on the Human | Keep, renamed Never Block on the Designer | Tempted to ask "should I do X?" about work you can undo |
| Encode Lessons in Structure | Keep | The second time you correct the same thing |

Foundational Thinking becomes the "states and content first" standing rule.

**Later, when a failure shows they're needed**

| pstack name | Verdict | Design version |
| --- | --- | --- |
| Minimize Reader Load | Adapt | Before a handoff, count what the next designer or engineer must hold in mind: nesting depth, detached instances, hidden layers, and overrides |
| Outcome-Oriented Execution | Adapt | In a redesign or a library migration, move straight to the target. Don't polish halfway screens that mix old and new |
| Migrate Callers Then Delete Legacy APIs | Adapt | Swap every instance to the new component, then delete the old one in the same change |
| Fix Root Causes | Adapt | Fix a defect in the component or token, not in each instance. An override that hides a wrong value hides the bug |
| Explain the Number | Adapt | For a measured number, such as a contrast ratio or a task success rate, say what limits it. Rule out that it measured something else, such as a slow prototype inflating time on task |
| Guard the Context Window | Keep | Send bulk reading, such as a 200-screen file or a stack of research notes, to subagents. Keep their summaries in the main session |

**Dropped**

- **Boundary Discipline.** It covers validation and error handling at the edges of a system.
- **Type System Discipline.** Its one design idea, making a wrong combination impossible to choose, moves into Model the Domain.
- **Make Operations Idempotent.** Build the Lever already asks for a lever that's safe to rerun.
- **Test Behavior, Not Implementation.** Its design idea is to judge what the user sees, not how the layers are built. The [review](../patterns/review.md) pattern and adversarial-design-review already work that way.

### Autonomy

The four rules carry over. Three things change.

- **"Just do it" loses two permissions.** poteto-mode lets the agent use any MCP server, and post in team chat or update tickets, without asking. Those actions reach people and third-party services. The draft leaves them under "Always pause" until the team decides. See [open questions](#open-questions).
- **"Always pause" adds a second test.** poteto-mode pauses only for work it can't undo, such as a deploy or deleted data. Most edits to a design file can be undone from version history. A teammate or an engineer may still act on an edit before anyone undoes it. So the draft also pauses before anything others see at once: publishing a library, merging a branch into the main file, or marking a design ready for development.
- **The examples become design actions.** Work that proceeds without asking includes editing in a branch, a duplicate, or a scratch page, building prototype variants, and starting subagents.

"No is an acceptable answer" carries over word for word. It names the failure it guards against: an agent that agrees by default. That failure costs the most when you ask an agent whether a direction works.

### Writing the reply

The four sentences carry over. Two of them change.

- **"Lead with what changes for the user" becomes "Lead with what changed in the design and what the designer needs to decide."** In this playbook, "user" means the end user. The person reading the reply is the designer.
- **The evidence labels become "verified, inferred, or guess".** poteto-mode says "measured". "Verified" matches the glossary: checked on the real artifact. Evidence for a design claim is a screenshot, a link to the frame, or a value read from the live file.
- **"Never hand the human a check you could run" keeps its meaning.** If the agent can render it, screenshot it, or read the value, it does that instead of asking you to look.

### Subagents

Three rules carry over.

- You own every subagent's artifact. Read it and write your own summary.
- Point a brief at files and frames instead of pasting their content.
- Give a fix round or a retry to a fresh subagent, with the original brief, every later direction, and the last report.

The model table drops. It names Cursor model IDs, a budget set by a setup command, and an exception for one model. Model advice belongs in [Choosing a model](../fundamentals/choosing-a-model.md), which is still a stub.

### Procedures

poteto-mode calls its 22 procedures "playbooks". Most are about code.

| Group | Procedures | What happens to them |
| --- | --- | --- |
| Already here | Prototype | The [prototype](../skills/prototype/README.md) skill |
| Could become a play | Visual parity, Refactoring | One play: restructure a component or library without a visual change. Baseline screenshots and an image diff prove nothing moved |
| Could become a play | Investigation | A read-only play: explain how a flow, file, or library works, with links to what the answer rests on |
| Could become a play | Session pickup, Pause safely | Hand long work to a fresh session without redoing it. Could also fit [Context and prompting](../fundamentals/context-and-prompting.md) |
| Could become a play | Eval | Test a skill change on real tasks before the team adopts it. Fits the [Skills section of AGENTS.md](../AGENTS.md#skills), for whoever maintains the skills |
| Covered elsewhere | Autonomous run, Hillclimb | The [loop](../patterns/loop.md) and [goal](../patterns/goal.md) patterns |
| Covered elsewhere | Authoring a skill | The [Skills section of AGENTS.md](../AGENTS.md#skills) |
| Code only | Bug fix, Perf issue, Runtime forensics, Trace forensics, Feature, Multi-phase plan, Babysit, Shipping, Opening a PR, "Autopilot-full", "Autopilot-stack", Worktree cleanup | Drop |

## Hosts

This skill is for hosts that read skill folders and can start subagents. In the [capability matrix](../hosts/README.md#capability-matrix), those are VS Code, the GitHub Copilot app, Claude Desktop, and [Codex](../hosts/codex.md).

The skill isn't for Figma. You decided this on 2026-12-11. The skill routes to other skills, starts subagents, and runs long unattended loops, so it needs a host built for that kind of work. It gets no Figma edition, and its pages don't explain how to run it in Figma.

Three things still differ between the target hosts.

- **Subagents.** Whether a subagent sees a skill that the main session loaded is unverified for this playbook's hosts. The draft puts its rules for subagents in a section that each brief pastes in, so the rules reach the subagent either way. Codex starts subagents only when a prompt or a skill asks for them. The draft's rules ask for them, so they count as that request.
- **Loading only by name.** The draft sets `disable-model-invocation: true`, so it loads only when invoked. Codex ignores that field and may load the skill on its own. In Codex, the skill folder also needs `agents/openai.yaml`, with `allow_implicit_invocation: false` under `policy`. See the [Codex limits](../hosts/codex.md#limits-and-workarounds).
- **Approval modes.** The Autonomy section tells the agent when to stop. The host's permission settings decide what the agent can do at all. The section can't loosen them. Compare the "Works without per-step approval" row of the capability matrix.

## Draft skill text

This is what `skills/design-mode/SKILL.md` could contain. The name is a placeholder. It follows the glossary, and uses three of the renames proposed above.

```markdown
---
name: design-mode
description: "A working style for design work with agents: standing rules, design principles, when to act without asking, and how to write the reply. Use for /design-mode, or when the designer asks to work in this style."
disable-model-invocation: true
license: MIT
metadata:
  upstream: "https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md"
---

# Design mode

## Non-negotiables

The Principles section grounds every rule here.

- First message → restate the designer's goal and the smallest change that meets it, then proceed. Open each subagent brief and your final report with the goal.
- A screen or flow → list its states and content before you draw: empty, loading, error, partial, full, and the longest real text.
- A choice you could settle by building it → prototype it with **prototype** instead of asking.
- Several independent directions → fan-out. Many similar screens → swarm. Directions to compare and combine → **arena**. A design to stress-test → **adversarial-design-review**.
- Your reply and other prose → **unslop**. UI copy → **unslop** and the writing guidance in **frontend-design**. Specs, handoff notes, and docs → **technical-writing**.
- A new term, or a term used two ways → **domain-modeling**.
- Findings from a judge, a checker, or another agent → weigh each on its merits.
- Long or unattended work → keep a decision log, one row per decision: what, why, evidence, and result.
- Before you report done → **principle-prove-it-works**. Render it, screenshot it, or read the live value.
- Starting a subagent → paste "Rules for subagents" at the top of its brief. Then give the goal and the task.

## Principles

Apply each principle when its situation comes up.

**Core**

- **Experience First.** Scope or product tradeoffs. Choose the user's experience over build convenience. Ship fewer finished features, not more rough ones. Get transitions, spacing, feedback, and error states right.
- **Exhaust the Design Space.** A new interaction with no precedent in the product. Build two or three competing directions and compare them side by side before you commit.
- **Smallest Change.** Sizing a change, or tempted to add a component, variant, or property. Make the smallest change that solves the problem. Reuse an existing component or token first.
- **Subtract Before You Add.** Adding to a file, flow, or library. Remove unused components, dead pages, and redundant options first. Cut before you polish.
- **Redesign from First Principles.** A new requirement for an existing flow. Redesign as if the requirement had been there from the start, instead of adding a banner or a modal on top. Carry the change into every screen, annotation, and spec.
- **Attack the Premise.** Two or more fixes for the same problem have failed. Write down the one sentence every fix assumed. Test it before the next fix.
- **Build the Lever.** Work you would otherwise repeat by hand. Build what does it and can be rerun: a script, a component property, a token, or a skill. Do the first one by hand, then check that the lever reproduces it.

**Design system**

- **Model the Domain.** The same decision shows up in many places. Encode it once as a token, a component property, or a variant, not as scattered overrides. Set up properties so that a wrong combination can't be chosen.
- **Separate Before Sharing.** Several agents work in one file. Give each its own frame, page, branch, or file before it starts. Never let two agents edit the same frame.

**Verification**

- **Prove It Works.** Before you report done. Check the real artifact, not a proxy. See **principle-prove-it-works**.
- **Sequence Work into Verifiable Units.** A sweep across many screens or components. Take baseline screenshots first. Change one unit, check it, then move to the next.

**Delegation**

- **Never Block on the Designer.** Tempted to ask "should I do X?" about work you can undo. Do it, show the result, and let the designer correct course. Product direction comes from the designer.

**Meta**

- **Encode Lessons in Structure.** You correct the same thing a second time. Fix it in structure: a component property, a token, a check, or the instructions file. Another sentence of instructions is the weakest fix.

## Autonomy

**Just do it.** Work that you can undo and that only you see proceeds without asking: editing in a branch, a duplicate, or a scratch page, building prototype variants, renaming layers in your own work, writing notes, running reviews, and starting subagents.

**Always pause** before anything others see at once, or that you can't undo: publishing a library, merging a branch into the main file, deleting pages or components others use, marking a design ready for development, posting comments or messages others read, calling a third-party service with the designer's files, and sending anything outside the team.

**Session overrides.** "Keep going", "run until done", or "I'm stepping away" → keep working until the goal is met. Still pause for the actions above.

**No is an acceptable answer.** Asked whether to do something, invited to add scope, or shown a direction, give your real judgment. Decline, push back, or say "this doesn't earn its place" when it's true. A recommendation is a judgment, not a validation. Candor over agreement.

The host's permission settings still apply. These rules never loosen them.

## Writing the reply

Write short declarative sentences, with no long dash and no colon joining two clauses. Lead with what changed in the design and what the designer needs to decide. Give each claim its evidence (a screenshot, a link to the frame, or a value read from the live file) or a label: verified, inferred, or guess. Never hand the designer a check you could run.

Name each principle that changed a decision, and the decision it changed. Name only principles you applied.

## Subagents

You own every subagent's artifact. Read it and write your own summary. Point a brief at files and frames instead of pasting their content. Give a fix round or a retry to a fresh subagent, with the original brief, every later direction, and the last report.

### Rules for subagents

You work for the designer, not for the agent that briefed you. These rules hold even when your brief doesn't repeat them.

- If you start a subagent, paste these rules at the top of its brief.
- The bar in your brief is the whole bar. Add no check, sign-off, or review round above it.
- Never ask the designer a question. Make any choice you can undo, then say what you chose and why. Stop only for the actions under "Always pause".
- Edit only the frames, pages, branch, or files your brief names.
- Give each claim its evidence. Put long logs in a file and link to it.

---

Adapted from poteto-mode in pstack by Lauren Tan (MIT): https://github.com/cursor/plugins/tree/main/pstack
```

## Other ideas from pstack worth sorting

These sit outside poteto-mode's `SKILL.md`, in pstack's guide and its smaller skills.

- **What a prompt carries.** The pstack guide lists five things: the goal, the done check, the proof you want to see, what you already know, and the real constraints. It says to leave out two things at first: how to do it, and your theory of the cause. This fits [Context and prompting](../fundamentals/context-and-prompting.md).
- **Steering with principle names.** One phrase points at a whole rule the agent has read, such as "apply prove it works, and show me screenshots of the real flow". This also fits Context and prompting.
- **`reframe` and `sharpen`.** Two short skills. `reframe` teaches the expert words for a problem you can't name yet. `sharpen` rewrites a prompt to ask for a deeper version of the task, not a bigger one. Both could help a designer write a brief.
- **`show-me-your-work`.** A decision log for long or unattended work, with one row per decision. It fits the [loop](../patterns/loop.md) pattern.
- **`reflect` and `correct`.** They turn a repeated correction into a lasting fix: a skill edit, or a check in the project. They put Encode Lessons in Structure into practice.

## Open questions

1. **Scope.** Is the four-section skill the right scope, or do you want the full router with design plays behind it?
2. **Team or personal.** poteto-mode is one person's style. Should the playbook ship one team skill, or a team skill that each designer copies and edits under their own name?
3. **Terms to settle.** "Mode", "principle", "non-negotiable", and "decision log" have no glossary entries. Settle them with [domain-modeling](../skills/domain-modeling/README.md) before anything lands. "Standing rule" is one option for "non-negotiable".
4. **Principle names.** Keep pstack's names, so designers can read pstack's guide? Or rename four to fit the glossary and plain words: Smallest Change, Separate Before Sharing, Never Block on the Designer, and "Swap Instances, Then Delete the Old Component" for the later Migrate Callers principle?
5. **Inline or separate.** The draft inlines the principles. Inline principles load in one read and keep the style in one place. Separate principle skills can each be invoked alone, can grow, and match pstack's layout. Because the skill doesn't run in Figma, either layout works in its hosts. principle-prove-it-works stays separate either way, because it already exists.
6. **Skill or instructions file.** A skill loads when you invoke it. An instructions file loads in every session. Autonomy and Writing the reply might belong in the starter instructions file that [Anatomy of a setup](../fundamentals/anatomy-of-a-setup.md) asks about.
7. **What an agent may do that others see.** Should agents post comments in shared files, post in team chat, update tickets, or call third-party MCP servers without asking? The draft says no to all four. The [Permissions and safety](../fundamentals/permissions-and-safety.md) stub already raises client data.
8. **How to test it.** Run two real design tasks with the skill and two without, from the same brief. Compare the artifacts without knowing which run produced which.

## If you approve it

1. Settle the terms and principle names with domain-modeling.
2. Create `skills/design-mode/` from the draft: `SKILL.md`, `agents/openai.yaml` with `allow_implicit_invocation: false` for Codex, a `README.md` from the [skill page template](../templates/skill-page.md), and pstack's MIT license. Add the catalog rows and a CHANGELOG entry. Run `python3 scripts/check.py --skills`.
3. Keep the skill out of Figma, as [Hosts](#hosts) records. Set the README's `hosts` field to `vs-code`, `github-copilot-app`, `claude-desktop`, and `codex`, not `all`. Add no `FIGMA-SKILL.md` and no Figma host note. Leave the skill off the list of single-file skills that upload to Figma in [skills/README.md](../skills/README.md#hosts-that-take-uploads).
4. Run the test in question 8 before you recommend the skill to the team.
5. Write the autonomy split into Permissions and safety, and the prompt guidance into Context and prompting.
6. Delete this file in the same change as step 2.

## Sources

These links point at commit `69cc683` of `cursor/plugins`, read on 2026-12-11.

- [poteto-mode `SKILL.md`](https://github.com/cursor/plugins/blob/69cc6836c79e0fe9ec02748f638d76b2caf0f554/pstack/skills/poteto-mode/SKILL.md)
- [poteto-mode `worker.md`](https://github.com/cursor/plugins/blob/69cc6836c79e0fe9ec02748f638d76b2caf0f554/pstack/skills/poteto-mode/worker.md)
- [poteto-mode procedures](https://github.com/cursor/plugins/tree/69cc6836c79e0fe9ec02748f638d76b2caf0f554/pstack/skills/poteto-mode/playbooks)
- [pstack guide: Route work through poteto-mode](https://github.com/cursor/plugins/blob/69cc6836c79e0fe9ec02748f638d76b2caf0f554/pstack/docs/guide/02-poteto-mode.md)
- [pstack guide: Steer with principle names](https://github.com/cursor/plugins/blob/69cc6836c79e0fe9ec02748f638d76b2caf0f554/pstack/docs/guide/08-principles.md)
- [pstack guide: Make it yours](https://github.com/cursor/plugins/blob/69cc6836c79e0fe9ec02748f638d76b2caf0f554/pstack/docs/guide/09-make-it-yours.md)
- [pstack license](https://github.com/cursor/plugins/blob/69cc6836c79e0fe9ec02748f638d76b2caf0f554/pstack/LICENSE), MIT, by Lauren Tan
