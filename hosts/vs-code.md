---
title: VS Code
type: host
level: 101
status: draft
hosts: [vs-code]
skills: []
updated: 2026-12-11
---

# VS Code

GitHub Copilot in VS Code runs agents in the editor's chat view. Use it when a design is in code or in files, such as prototypes, design tokens, documentation, and component libraries.

## At a glance

| Capability | Status | Checked |
| --- | --- | --- |
| Starts subagents | Yes | 2026-12, [Subagents](https://code.visualstudio.com/docs/agents/run/subagents) |
| Model choice per subagent | Yes. The `model` field in a custom agent file (`.github/agents/*.agent.md`) sets the model | 2026-12, [Custom agent file reference](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference) |
| Loads skills from | Project skills in `.github/skills/`, `.claude/skills/`, or `.agents/skills/`. Personal skills in `~/.copilot/skills/` | 2026-12, [Agent Skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) |
| One file per skill | No | 2026-12, same source |
| Instructions file it reads | `AGENTS.md` or `.github/copilot-instructions.md`, plus `.github/instructions/*.instructions.md` scoped to matching files | 2026-12, [Custom instructions reference](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference) |
| Goal feature | "Advanced Autopilot", experimental. A separate model checks progress against the original request after each turn | 2026-12, [Approvals](https://code.visualstudio.com/docs/agents/run/approvals) |
| Plans before acting | Yes, the **Plan** agent, started with `/plan` | 2026-12, [Planning](https://code.visualstudio.com/docs/agents/run/planning) |
| Works without per-step approval | Yes, **Autopilot** | 2026-12, [Approvals](https://code.visualstudio.com/docs/agents/run/approvals) |
| Agent sees rendered UI | Yes. Built-in browser tools open a page, take screenshots, and click elements | 2026-12, [Browser tools](https://code.visualstudio.com/docs/agents/run/browser-tools) |

## Setup

- Open the project folder. Put skills in `.github/skills/<name>/` and project guidance in `AGENTS.md` at the root.
- VS Code can run agents from Copilot, Claude, or Codex. VS Code calls these three "harnesses". For the playbook term, see [host commands and labels](../GLOSSARY.md#host-commands-and-labels). Copilot and Codex read `AGENTS.md`, and Claude reads `CLAUDE.md`. This playbook's `CLAUDE.md` points to `AGENTS.md`, so all three get the same instructions.
- To define roles for an [agent team](../patterns/agent-team.md), add one custom agent file for each role in `.github/agents/`. Each file sets its own model and tools.

## Tips

- In the built-in browser, **Add to Chat > Comment on Elements** sends an element's HTML, CSS, and a screenshot to the agent. Then ask the agent to check the element at desktop and mobile widths. _Source: [Browser tools](https://code.visualstudio.com/docs/agents/run/browser-tools)._
- Use a strong model for `/plan` and a cheaper one to carry out the approved plan. _Source: [Planning](https://code.visualstudio.com/docs/agents/run/planning)._
- A "do not edit" instruction doesn't stop a subagent from editing. To make a role a [judge](../GLOSSARY.md), open its agent file and restrict its tools to reading and searching. _Source: [Subagents](https://code.visualstudio.com/docs/agents/run/subagents)._

## Host notes collected from other pages

- [Goal](../patterns/goal.md): no `/goal`. "Advanced Autopilot" is the closest feature.
- [Agent team](../patterns/agent-team.md): custom agent files set each role's model and tools.
- [Verification](../patterns/verification.md): built-in browser tools let the agent check rendered UI.
- [Choosing a model](../fundamentals/choosing-a-model.md): **Auto**, **Copilot Fusion**, model routers, and the `model` field in custom agent files.
- [Authoring a skill](../fundamentals/authoring-a-skill.md): `disable-model-invocation` and `user-invocable` control who can invoke a skill.

## Limits and workarounds

- Unverified: whether subagents in the Copilot agent always honor the `model` field, and whether parallel subagents run at the same time.
- "Advanced Autopilot" is experimental. Turn it on with the `chat.autopilot.advanced.enabled` setting.

## Sources

- [VS Code agent docs](https://code.visualstudio.com/docs/agents/run/subagents), pages linked above, checked 2026-12.
