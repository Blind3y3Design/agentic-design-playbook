---
title: Figma
type: host
level: 101
status: draft
hosts: [figma]
skills: []
updated: 2026-12-11
---

# Figma

Figma has two agents. The Figma agent works on the canvas in design files. Figma Make builds working prototypes and apps from prompts. Both share the same custom skills.

## At a glance

| Capability | Figma agent | Figma Make | Checked |
| --- | --- | --- | --- |
| Starts subagents | Unverified | Unverified | 2026-12, [Figma agent](https://help.figma.com/hc/en-us/articles/37998629035799-Work-with-the-Figma-agent-in-design-files), [Figma Make](https://help.figma.com/hc/en-us/articles/31304485164695-Create-a-Figma-Make-file) |
| Model choice per subagent | No. Figma chooses the model automatically | No. One model per prompt, from a menu in the chat box | 2026-12, [Figma's approach to AI](https://www.figma.com/ai/our-approach/), [Select a model in Make](https://help.figma.com/hc/en-us/articles/36400680326551-Select-an-AI-model-to-use-in-Figma-Make) |
| Loads skills from | Uploads or skills written in the chat | Same | 2026-12, [Custom skills](https://help.figma.com/hc/en-us/articles/40283639496599-Create-and-manage-custom-skills-in-Figma) |
| One file per skill | Yes. No `references/`, `scripts/`, or `assets/` folders | Yes | 2026-12, same source |
| Instructions file it reads | Unverified | `guidelines/Guidelines.md`, read on every prompt | 2026-12, [Guidelines in Make](https://help.figma.com/hc/en-us/articles/33665861260823-Add-guidelines-to-Figma-Make) |
| Goal feature | Unverified | Unverified | 2026-12 |
| Plans before acting | Unverified | Plan mode, from Add context > Plan or `/plan` | 2026-12, [Plan mode in Make](https://help.figma.com/hc/en-us/articles/40830441709719-Use-plan-mode-in-Figma-Make) |
| Works without per-step approval | Runs until done. You can Stop or Undo | Runs until done. Edits from the Edit tool wait for Apply | 2026-12, [Figma agent](https://help.figma.com/hc/en-us/articles/37998629035799-Work-with-the-Figma-agent-in-design-files), [Edit a Make file](https://help.figma.com/hc/en-us/articles/42009840449175-Edit-a-Figma-Make-file) |
| Agent sees rendered UI | Unverified | Unverified. You see a live preview | 2026-12, same sources |

## Setup

- Add a skill from the prompt box: Skills > Add skill > Upload a file. The skill's name becomes its slash command. Skills follow your account into every file.
- Publish a skill to your team, workspace, or organization from Manage skills, so the whole team uses the same version.
- Upload these skills as they are: [arena](../skills/arena/README.md), [frontend-design](../skills/frontend-design/README.md), [principle-prove-it-works](../skills/principle-prove-it-works/README.md), [prototype](../skills/prototype/README.md), [technical-writing](../skills/technical-writing/README.md), and [unslop](../skills/unslop/README.md). For adversarial-design-review, upload its Figma edition, [FIGMA-SKILL.md](../skills/adversarial-design-review/FIGMA-SKILL.md), not its `SKILL.md`. domain-modeling has no Figma edition.
- In Figma Make, `guidelines/Guidelines.md` is read on every prompt. Keep it short and direct, and point from it to smaller files in `guidelines/`.

## Tips

- Name only one skill per prompt. If a prompt names several, only the first is invoked. _Source: [Custom skills](https://help.figma.com/hc/en-us/articles/40283639496599-Create-and-manage-custom-skills-in-Figma)._
- In Figma Make, after you switch models, the next prompt can't invoke a skill. Invoke it from the prompt after that. _Source: same._
- Write a skill's trigger as a requirement ("use whenever X") rather than a restriction ("use only when X"), so the agent applies it reliably. _Source: same._
- Turn on plan mode for the first prompt of a complex build in Figma Make. It costs more up front and saves rework. _Source: [Plan mode in Make](https://help.figma.com/hc/en-us/articles/40830441709719-Use-plan-mode-in-Figma-Make)._
- Connect a library and use `@` to reference its components when you prompt the Figma agent. _Source: [Figma agent](https://help.figma.com/hc/en-us/articles/37998629035799-Work-with-the-Figma-agent-in-design-files)._

## Host notes collected from other pages

- [Arena](../patterns/arena.md): runs in sequential mode, and the model must be chosen before invoking a skill.
- [arena skill](../skills/arena/README.md): same note.
- [Explore directions with an arena](../plays/explore-directions-with-an-arena.md): only the first skill named in a prompt is invoked.
- [Swarm](../patterns/swarm.md): no documented subagents, so batches run one after another.
- [Verification](../patterns/verification.md): agents outside Figma can take screenshots of the canvas through Figma's MCP server.

## Limits and workarounds

- No documented subagents, so patterns that need several independent agents run one attempt at a time. See the sequential mode in [Arena](../patterns/arena.md#running-modes).
- Skills with companion files need a single-file [edition](../skills/README.md#figma-editions), saved as `FIGMA-SKILL.md` in the skill's folder.
- Agents in other hosts can work on the canvas through Figma's MCP server. That path follows the other host's capabilities, not this page.

## Sources

- [Create and manage custom skills in Figma](https://help.figma.com/hc/en-us/articles/40283639496599-Create-and-manage-custom-skills-in-Figma), checked 2026-12.
- Other pages linked above, checked 2026-12.
