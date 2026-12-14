---
title: council
type: skill
level: deep-dive
status: draft
hosts: all
skills: [council]
updated: 2026-12-14
---

# council

Makes an agent run a [council](../../patterns/council.md): five seats argue one design decision from different lenses, judges score the candidates blind, and the agent writes a verdict.

## When to use it

Use it for a decision that is costly to get wrong, while the options are still open and no artifact exists yet. "Should onboarding be a checklist or a guided tour?" is a council question.

Use a different skill in these cases:

- **You have a design and want to know what is weak in it.** Run [adversarial-design-review](../adversarial-design-review/README.md).
- **You have several designs and want to know which is strongest.** Run adversarial-design-review in `comparative` mode.
- **You want an artifact made.** Run [arena](../arena/README.md).

The skill runs only when you invoke it by name, as `/council` or "council this". Hosts don't load it on their own.

A council works with one model. More models add range, because seats on different model families don't share the same gaps. The number of models you choose sets the number of subagents:

| Models you choose | Seats | Judges | Second verdict | Subagents |
| --- | --- | --- | --- | --- |
| One | Five, all on that model | Two | One | 8 |
| Three | Five, with the models dealt in rotation | Three, one per model | One, on a different family than the orchestrator | 9 |

When the host can't start subagents, one agent writes all five candidates in turn. That run has no judges and no second verdict, and the run note says so.

## How to invoke it

```text
/council <the decision, as a question>.
Options: <the options you're weighing, if you have them>.
Grounding: <files, frames, or pages the decision depends on>.
At stake: <what goes wrong if the decision is wrong>.
```

For example:

```text
/council Should onboarding for a new workspace be a checklist or a guided tour?
Options: a five-item checklist on the home page, or a four-step tour over the real UI.
Grounding: the Onboarding frames, and research/onboarding-interviews.md.
At stake: activation in the first session. We can build one option before the March release.
```

The skill then takes these steps:

1. Frames the decision as a neutral question, and writes a rubric of three to five gradeable criteria.
2. Asks you to choose models for the seats and the judges, and offers once to save your choice as two lines in the project's instructions file.
3. Runs the five phases and gives you a verdict in chat, with a short run note.

The verdict has five parts:

- Where the seats agree.
- Where the seats disagree, and what evidence would settle it.
- What the judges caught.
- The recommendation, checked against the rubric.
- The first step.

When the evidence can't separate the options, the recommendation is the smallest test that would decide.

## How it fits with patterns and plays

- It runs the [council](../../patterns/council.md) pattern, which starts with a [fan-out](../../patterns/fan-out.md).
- Its last phase applies [principle-prove-it-works](../principle-prove-it-works/README.md) when that skill is installed.
- It shares its model choice with the [arena](../arena/README.md) skill. When the project's instructions file has the arena's two model lines and no council lines, the council offers those models as its default.
- No play uses it yet.

## Host notes

> **Host note: Figma.** Neither Figma agent documents subagents or lets you choose a model per agent. As a result, council runs in sequential mode there, with one model in every seat, no judges, and no second verdict. In Figma Make, after you switch models, your next prompt can't invoke a skill. Pick the model, send one prompt, then invoke `/council`. _Checked 2026-12. Source: [Custom skills](https://help.figma.com/hc/en-us/articles/40283639496599-Create-and-manage-custom-skills-in-Figma)._

> **Host note: Codex.** Codex ignores `disable-model-invocation`, so the `agents/openai.yaml` file in this folder keeps council to by-name only. In Codex, invoke it as `$council`. _Checked 2026-12. Source: [Codex `openai.yaml` reference](https://github.com/openai/codex/blob/d5532b08a11d1af132be7c9e268511aac65172a8/codex-rs/skills/src/assets/samples/skill-creator/references/openai_yaml.md)._

## Files

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | The five-phase council process the agent follows |
| [agents/openai.yaml](agents/openai.yaml) | Keeps the skill to by-name only in Codex |

## Credit and license

Original to this playbook. The method follows [LLM Council](https://github.com/karpathy/llm-council) by Andrej Karpathy: several models answer, judge each other's answers blind, and one writes the result. The five lenses come from the [LLM Council skill](https://github.com/aiwithremy/claude-skills-llm-council) by Ole Lehmann, which runs the method on one model. That skill has no license file, so this playbook doesn't copy its text.

This skill differs from both in five ways:

- It writes a rubric before any seat answers.
- It deals the models you choose across the seats, and still runs on one model.
- Each seat answers in a fixed format, so a judge can't tell the lens or the model from the voice.
- The Outsider seat answers without the grounding.
- A second agent writes its own verdict from the same material, and the two verdicts are compared.
