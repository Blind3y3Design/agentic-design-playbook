---
title: Choosing a model
type: concept
level: intermediate
status: draft
hosts: all
skills: [arena]
updated: 2026-12-11
---

# Choosing a model

The [model](../GLOSSARY.md) decides how well an agent reasons, how fast it works, and what each run costs. Match the model to the job, and mix model families when you want a range of options.

## Why it matters for designers

Give the same brief to two models and you get two different layouts. Models differ in judgment, speed, cost, and the mistakes they tend to make. Once you know how they differ, you can put a strong model where judgment matters, such as framing a task or judging candidates. You can put a fast, cheap model where the work repeats, such as renaming layers across 200 frames. Choosing well saves time and money, and widens the range of directions you see.

## The idea

### What differs between models

| Difference | What it means | Why it matters in design work |
| --- | --- | --- |
| Family | The provider and line a model comes from, such as Anthropic's Claude, OpenAI's GPT, or Google's Gemini | Models in one family share tendencies and blind spots. Two families give more range than two models from one family |
| Tier | Within a family, larger models reason better but run slower and cost more. Smaller models are fast and cheap | The right tier keeps a swarm affordable and a judge sharp |
| Reasoning effort | A setting on some models that lets them think longer before they act | Higher effort helps with hard problems that take many steps. On simple tasks, it adds time and cost |
| Context window | How much text, images, and files a model can hold at once, measured in tokens, which are small chunks of text | A large design file or a stack of research can overflow it. Split the reading across subagents, or choose a model with a larger window |
| Image input | Whether the model can read screenshots and images | [Verification](../patterns/verification.md) of rendered UI needs a model that can see the screenshot |

### Match the model to the job

| Job | What it needs | Choose |
| --- | --- | --- |
| Framing a task, planning, or writing a brief | Judgment | A strong model, with higher effort |
| Judging candidates, or running a review | Judgment, and independence from the work | A strong model from a different family than the agent that did the work |
| Combining candidates, such as grafting in an arena | Judgment | A strong model |
| Exploring directions in a fan-out | Range | Models from at least two families |
| Repeated production, such as a swarm across 40 screens | Speed and consistency | One fast, cheaper model for every part |
| Checking rendered UI | Image input | A model that reads screenshots |

Two rules follow from the table:

- **Plan with a strong model, then build with a cheaper one.** Use a strong model to plan and agree on the approach. Then give the approved plan to a faster model to carry out.
- **Mix families for range, and use one model for consistency.** A [fan-out](../patterns/fan-out.md) or an [arena](../patterns/arena.md) gains from different families. A [swarm](../patterns/swarm.md) uses one model, so its parts look like they belong together.

### Choose the judge from another family

A [judge](../GLOSSARY.md) from the same family as the agent that did the work tends to share its blind spots. It misses what the work misses. Choose the judge from a different family. In an arena, also choose it from a different family than the orchestrator. See [Choosing models in Arena](../patterns/arena.md#choosing-models).

### Let the host choose, or choose yourself

Some hosts offer an automatic setting that picks a model for each request, based on how hard the task looks and which models are available. Automatic choice suits everyday work. Choose the model yourself when the choice is part of the method, such as the [seats](../GLOSSARY.md) in an arena or the judge in a review. An automatic setting optimizes each request on its own. It doesn't know that your arena needs a different family in each seat.

### Record standing choices

When the team settles on a choice, write it down, so nobody chooses again on every run:

- In the [instructions file](../GLOSSARY.md). The [arena](../skills/arena/README.md) skill reads its `arena runners:` and `arena cross-judge pool:` lines from there.
- In a host's agent files, which set a model for each role, where the host supports them. See the host notes.

Model names change within months. Keep named versions in the dated list in the next section, and name the family and the tier everywhere else.

### Preferred models

As of 2026-12-11, the team prefers these models. Check the list before you choose a model, and update it, with the new date, when the team's choice changes.

| Model | Family |
| --- | --- |
| Claude Opus 5.5 | Anthropic's Claude |
| Claude Fable 5.2 | Anthropic's Claude |
| Gemini 4 Neon | Google's Gemini |
| GPT-6.3 Astra | OpenAI's GPT |

The list spans three families. An arena can put a different family in each seat, and a judge can come from a family that the agent doing the work doesn't use. Not every host offers every model. Check the host's model picker.

## In practice

- **An arena for an onboarding direction.** Three seats across two families. The judge comes from a family other than the orchestrator's.
- **A swarm that renames layers across 200 frames.** One fast model in every part. The check catches mistakes, not the model.
- **A review before handoff.** A strong model with high effort, from a different family than the one that produced the design. See [Review concepts before handoff](../plays/review-concepts-before-handoff.md).
- **A plan for a library migration.** A strong model writes the plan, and you approve it. A faster model carries it out, one component at a time.
- **A disappointing result.** Before you switch models, check the brief and the context. Missing context causes more bad results than the model does.
- **Cost.** Each seat in a fan-out is a full run, so three seats cost at least three times one run, plus the judge. Higher effort and stronger tiers cost more per run.

## Host notes

> **Host note: VS Code.** The model picker offers **Auto**, which picks one model for each request from the task's complexity and the models available. Where offered, **Copilot Fusion** can also run several models on one task. A model router sends requests to models by rules you write, such as a faster model for small edits. A custom agent file sets the model for one role, in its `model` field. _Checked 2026-12. Sources: [Automatic model selection](https://code.visualstudio.com/docs/agent-customization/automatic-model-selection), [Custom agent file reference](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference)._

> **Host note: GitHub Copilot app.** Each session has pickers for the model and the reasoning effort. **Auto** lets Copilot pick the model, with three tiers: **Efficiency**, **Balance**, and **Intelligence**. Choosing a model for each subagent in the app is unverified. _Checked 2026-12. Sources: [Agent sessions](https://docs.github.com/en/copilot/how-tos/github-copilot-app/agent-sessions), [About auto model selection](https://docs.github.com/copilot/concepts/models/auto-model-selection)._

> **Host note: Claude Code, including Claude Desktop's Code tab.** The `opusplan` setting uses a stronger model in **Plan** mode and a faster one to carry out the plan. `/effort` sets the reasoning effort. Agent files in `.claude/agents/` set a model for each role. _Checked 2026-12. Sources: [Model configuration](https://code.claude.com/docs/en/model-config), [Subagents](https://code.claude.com/docs/en/sub-agents)._

> **Host note: Codex.** Custom agent files in `.codex/agents/` or `~/.codex/agents/` set a model for each role. _Checked 2026-12. Source: [Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)._

> **Host note: Figma.** The Figma agent chooses its model automatically. Figma Make uses one model per prompt, chosen from a menu in the chat box. In Figma Make, after you switch models, the next prompt can't invoke a skill. _Checked 2026-12. Sources: [Figma's approach to AI](https://www.figma.com/ai/our-approach/), [Select a model in Make](https://help.figma.com/hc/en-us/articles/36400680326551-Select-an-AI-model-to-use-in-Figma-Make)._

## Common misconceptions

- **"The biggest model is always best."** It's slower and costs more. On repeated production work, it does no better than a fast model.
- **"Another model will fix a bad result."** Missing context and an unclear end state cause more bad results than the model does.
- **"More reasoning effort is always better."** On simple tasks, it adds time and cost without a better result.
- **"A judge on the same model is independent."** It shares the blind spots of the agent that did the work.
- **"Automatic choice knows my method."** It picks the best model for each request on its own. It doesn't spread an arena's seats across families.

## Related

- Glossary: [Model, Judge, Seat](../GLOSSARY.md)
- Patterns: [Arena](../patterns/arena.md), [Fan-out](../patterns/fan-out.md), [Swarm](../patterns/swarm.md), [Verification](../patterns/verification.md)
- Plays: [Explore directions with an arena](../plays/explore-directions-with-an-arena.md), [Test a skill before the team adopts it](../plays/test-a-skill-before-the-team-adopts-it.md)
- Skills: [arena](../skills/arena/README.md)

## Sources

- [Model configuration](https://code.claude.com/docs/en/model-config), Claude Code docs, checked 2026-12.
- [About auto model selection](https://docs.github.com/copilot/concepts/models/auto-model-selection), GitHub Docs, checked 2026-12.
- [Automatic model selection](https://code.visualstudio.com/docs/agent-customization/automatic-model-selection), VS Code docs, checked 2026-12.
- [Arena](../patterns/arena.md#choosing-models), this playbook.
