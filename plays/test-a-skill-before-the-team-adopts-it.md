---
title: Test a skill before the team adopts it
type: play
level: deep-dive
status: draft
hosts: all
skills: [arena]
updated: 2026-12-14
---

# Test a skill before the team adopts it

Find out whether a new or changed skill does what it's for on real design work, before the whole team installs it. You end up with a decision to adopt, trim, or reject the skill, backed by blind comparisons of real artifacts.

## Use this play when

- "We changed adversarial-design-review. Is the new version better, or only longer?"
- "Should the team install agent-flow?"
- "This skill loads on requests it shouldn't."

Skip it for a typo fix. Run it for a new skill, or for a change to how a skill decides.

## You need

- The version you're testing, and what you compare it against: the current version, or no skill at all.
- Two or more real design tasks, plus one task the skill shouldn't affect.
- A host that can start subagents, and models from at least two families. See [Choosing a model](../fundamentals/choosing-a-model.md).
- A separate location for each run, with names that don't mention a test.
- Optional: the [arena](../skills/arena/README.md) skill, whose judge setup this play borrows.

## Steps

### 1. Freeze what you're comparing

Name what the skill is for. Many skills aim at a better artifact. Some aim at something else, such as the same review format from every designer, or a trail you can follow after an [autonomous run](../patterns/autonomous-run.md). The checks and the rule for adopting the skill measure that aim. The comparison run shows what the aim costs, such as extra time.

Name the version you're testing and the version you're comparing it with. Write down the tasks, the checks, and the result that would make you adopt the skill. Do this before you run anything. A rule decided after you see results lets you talk yourself into either answer.

### 2. Pick real tasks

Use two or more tasks the team really does, written the way a designer would ask. Add one task the skill shouldn't change, such as a quick copy edit. That task catches a skill that loads where it shouldn't, or that slows down unrelated work.

### 3. Write the checks first

Start with checks that give the same answer every time, such as "uses only Core tokens", "every state exists", or "every button leads somewhere". Then write a [rubric](../GLOSSARY.md) of three to six criteria for what needs judgment, such as hierarchy and clarity. Include checks for what the skill is for. For a skill built for autonomous runs, check whether someone new to the work can say what the agent decided and why from the reply and the decision log alone, whether the folder is clean, and whether the agent paused only where it should. Keep the checks and the rubric away from the agents doing the tasks.

### 4. Hide the test from the agents

Each run must look like ordinary work. Leave out words such as "test", "compare", "score", and "rubric" from the prompts, the folder names, and the file names. Don't tell a run that other runs exist. Don't ask a run which skills it applied. Judge that from what it made.

### 5. Run every task both ways

Run each task with the version you're testing and with the comparison, on the same model. Give each run a fresh session and its own location. A fresh session matters, because context left over from writing the skill hides gaps in it. Run each pair at least twice when results vary between runs. If the team uses several model families, run on more than one. This is a [fan-out](../patterns/fan-out.md).

### 6. Grade, then judge blind

Run the fixed checks first. If they decide the result, stop there. Otherwise, a [judge](../GLOSSARY.md) from a different model family scores the artifacts against the rubric. It sees them labeled only as A and B, never by version or model. When it compares pairs, run it twice with the order swapped, and count a verdict that flips as a tie. Check whether the winner is simply the longer one.

### 7. Read every artifact yourself

Read each artifact from start to finish, and compare your verdict with the judge's. A disagreement means that the judge is biased or the rubric is ambiguous. From each run's files, confirm that the run with the new version loaded it and the comparison run didn't. See [Verification](../patterns/verification.md).

### 8. Decide and record it

Adopt, trim, or reject the skill. Trim when part of the skill made no difference: remove that part, then test again. Record the decision and a short summary of the evidence in the CHANGELOG, with the scope of the test: how many tasks, runs, and models. Keep the full report with the test's files, outside the playbook.

## What good looks like

- The rule for adopting the skill was written before any run, and it measures what the skill is for.
- No run could tell it was part of a test.
- The fixed checks, the judge, and your own reading agree, or the report explains why they don't.
- The unrelated task came out the same with and without the skill.

## Host notes

> **Host note: Claude Code, including Claude Desktop's Code tab.** To make the comparison run without a project or personal skill, set the skill to "off" in `skillOverrides`. The skill-creator plugin runs the comparison for you. It runs each test case in its own subagent, grades the results, and runs a blind comparison between two versions of a skill. _Checked 2026-12. Source: [Evaluate and iterate on a skill](https://code.claude.com/docs/en/skills#evaluate-and-iterate-on-a-skill)._

## Pitfalls

- **Testing the wrong aim.** A skill built to leave a trail won't make a better artifact than a run without it. Judged on the artifact alone, it loses on time.
- **Testing on made-up tasks.** A skill that wins on toy tasks can lose on real ones.
- **Prompts that give the test away.** An agent that knows it's being tested behaves differently.
- **One run of each.** Two runs of the same brief can differ more than the two versions do. Call a gap inside that spread inconclusive.
- **Trusting the agent's own account.** "I applied the skill" is a [proxy](../GLOSSARY.md). Check what it read and what it made.
- **The longer artifact wins.** Judges tend to favor length. Check for it.

## Related

- Patterns: [Fan-out](../patterns/fan-out.md), [Arena](../patterns/arena.md), [Verification](../patterns/verification.md)
- Skills: [arena](../skills/arena/README.md)
- Fundamentals: [Authoring a skill](../fundamentals/authoring-a-skill.md)

## Sources

- [Evaluating skill output quality](https://agentskills.io/skill-creation/evaluating-skills), Agent Skills docs, checked 2026-12.
- [Eval](https://github.com/cursor/plugins/blob/69cc6836c79e0fe9ec02748f638d76b2caf0f554/pstack/skills/poteto-mode/playbooks/eval.md), a procedure in pstack's poteto-mode by Lauren Tan, checked 2026-12.
