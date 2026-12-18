---
title: Figma
type: host
level: 101
status: draft
hosts: [figma]
skills: []
updated: 2026-12-18
---

# Figma

Figma has two agents. The Figma agent works on the canvas in design files. Figma Make builds working prototypes and apps from prompts. Both use the same custom skills.

## At a glance

| Capability | Figma agent | Figma Make | Checked |
| --- | --- | --- | --- |
| Starts subagents | Unverified | Unverified | 2026-12, [Figma agent](https://help.figma.com/hc/en-us/articles/37998629035799-Work-with-the-Figma-agent-in-design-files), [Figma Make](https://help.figma.com/hc/en-us/articles/31304485164695-Create-a-Figma-Make-file) |
| Model choice per subagent | No. Figma chooses the model automatically | No. One model per prompt, from a menu in the chat box | 2026-12, [Figma's approach to AI](https://www.figma.com/ai/our-approach/), [Select a model in Make](https://help.figma.com/hc/en-us/articles/36400680326551-Select-an-AI-model-to-use-in-Figma-Make) |
| Loads skills from | Uploads or skills written in the chat | Same | 2026-12, [Custom skills](https://help.figma.com/hc/en-us/articles/40283639496599-Create-and-manage-custom-skills-in-Figma) |
| One file per skill | Yes. No `references/`, `scripts/`, or `assets/` folders | Yes | 2026-12, same source |
| Instructions file it reads | Unverified | `guidelines/Guidelines.md`, read on every prompt | 2026-12, [Guidelines in Make](https://help.figma.com/hc/en-us/articles/33665861260823-Add-guidelines-to-Figma-Make) |
| Goal feature | Unverified | Unverified | 2026-12 |
| Plans before acting | Unverified | **Plan** mode, from **Add context > Plan** or `/plan` | 2026-12, [Plan mode in Make](https://help.figma.com/hc/en-us/articles/40830441709719-Use-plan-mode-in-Figma-Make) |
| Works without per-step approval | Runs until done. You can **Stop** or **Undo** | Runs until done. Edits from the **Edit** tool wait for **Apply** | 2026-12, [Figma agent](https://help.figma.com/hc/en-us/articles/37998629035799-Work-with-the-Figma-agent-in-design-files), [Edit a Make file](https://help.figma.com/hc/en-us/articles/42009840449175-Edit-a-Figma-Make-file) |
| Agent sees rendered UI | Unverified | Unverified. You see a live preview | 2026-12, same sources |

## Setup

- To add a skill, select **Skills > Add skill > Upload a file** in the prompt box. The skill's name becomes its slash command. Skills belong to your account and work in every file.
- From **Manage skills**, publish a skill to your team, workspace, or organization so the whole team uses the same version.
- Upload these skills as they are: [arena](../skills/arena/README.md), [council](../skills/council/README.md), [frontend-design](../skills/frontend-design/README.md), [next-step](../skills/next-step/README.md), [principle-prove-it-works](../skills/principle-prove-it-works/README.md), [prototype](../skills/prototype/README.md), [technical-writing](../skills/technical-writing/README.md), and [unslop](../skills/unslop/README.md). For adversarial-design-review, upload its Figma edition, [FIGMA-SKILL.md](../skills/adversarial-design-review/FIGMA-SKILL.md), not its `SKILL.md`. The domain-modeling skill has no Figma edition.
- Figma Make reads `guidelines/Guidelines.md` on every prompt. Keep the file short and direct. Point from it to smaller files in `guidelines/`.

## Tips

- Name only one skill per prompt. If a prompt names several, only the first is invoked. _Source: [Custom skills](https://help.figma.com/hc/en-us/articles/40283639496599-Create-and-manage-custom-skills-in-Figma)._
- In Figma Make, after you switch models, the next prompt can't invoke a skill. Invoke the skill in the prompt after that. _Source: same._
- Write a skill's trigger as a requirement ("use whenever X"), not a restriction ("use only when X"). Then the agent applies the skill reliably. _Source: same._
- In Figma Make, turn on **Plan** mode for the first prompt of a complex build. **Plan** mode costs more at the start and saves rework. _Source: [Plan mode in Make](https://help.figma.com/hc/en-us/articles/40830441709719-Use-plan-mode-in-Figma-Make)._
- Connect a library. When you prompt the Figma agent, use `@` to reference the library's components. _Source: [Figma agent](https://help.figma.com/hc/en-us/articles/37998629035799-Work-with-the-Figma-agent-in-design-files)._

## Host notes collected from other pages

- [Arena](../patterns/arena.md): runs in sequential mode, and you must choose the model before you invoke a skill.
- [arena skill](../skills/arena/README.md): same note.
- [council skill](../skills/council/README.md): runs in sequential mode with no judges and no second verdict, and you must choose the model before you invoke a skill.
- [Explore directions with an arena](../plays/explore-directions-with-an-arena.md): only the first skill named in a prompt is invoked.
- [Swarm](../patterns/swarm.md): no documented subagents, so batches run one after another.
- [Verification](../patterns/verification.md): agents outside Figma can take screenshots of the canvas through Figma's MCP server.
- [Restructure components without visual changes](../plays/restructure-components-without-visual-changes.md): the same MCP screenshots capture the baseline and the comparison.
- [Choosing a model](../fundamentals/choosing-a-model.md): the Figma agent chooses its model, and Figma Make uses one model per prompt.
- [Authoring a skill](../fundamentals/authoring-a-skill.md): one file per skill, only the first skill named in a prompt runs, and triggers work best as requirements.

## Limits and workarounds

- No documented subagents, so patterns that need several independent agents run one attempt at a time. See the sequential mode in [Arena](../patterns/arena.md#running-modes).
- Skills with companion files need a single-file [edition](../skills/README.md#figma-editions), saved as `FIGMA-SKILL.md` in the skill's folder.
- Agents in other hosts can work on the canvas through Figma's MCP server. In that case, the other host's capabilities apply, not the ones on this page.

## Sources

- [Create and manage custom skills in Figma](https://help.figma.com/hc/en-us/articles/40283639496599-Create-and-manage-custom-skills-in-Figma), checked 2026-12.
- Other pages linked above, checked 2026-12.
