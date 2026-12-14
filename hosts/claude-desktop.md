---
title: Claude Desktop
type: host
level: 101
status: draft
hosts: [claude-desktop]
skills: []
updated: 2026-12-11
---

# Claude Desktop

Claude Desktop has two places where agents work. Cowork carries out tasks across files, apps, and the web. The Code tab runs Claude Code, so most Claude Code features documented for the command line also apply there.

## At a glance

| Capability | Cowork | Code tab | Checked |
| --- | --- | --- | --- |
| Starts subagents | Yes, it splits work into parallel parts | Yes | 2026-12, [Get started with Cowork](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork), [Claude Code Desktop](https://code.claude.com/docs/en/desktop) |
| Model choice per subagent | Unverified | No setting in the app. Agent files in `.claude/agents/` set a model in Claude Code | 2026-12, same sources and [Subagents](https://code.claude.com/docs/en/sub-agents) |
| Loads skills from | Uploads and skills synced to your Claude account. It doesn't read `~/.claude/` | `.claude/skills/` in the project, `~/.claude/skills/` | 2026-12, [Use skills](https://claude.com/docs/skills/how-to.md), [Claude Code Desktop](https://code.claude.com/docs/en/desktop) |
| One file per skill | No. A ZIP, a `.skill` file, or a single `.md` | No | 2026-12, same sources |
| Instructions file it reads | `CLAUDE.md` in the working folder | `CLAUDE.md` | 2026-12, same sources |
| Goal feature | Unverified | `/goal`, judged by a separate model | 2026-12, [Keep Claude working toward a goal](https://code.claude.com/docs/en/goal) |
| Plans before acting | Shows a plan for you to review. **Manual** mode asks before actions | **Plan** mode | 2026-12, same sources |
| Works without per-step approval | **Auto**, or **Skip all approvals** | **Auto**, or **Bypass permissions** | 2026-12, [Cowork safety](https://claude.com/docs/cowork/safety.md), [Claude Code Desktop](https://code.claude.com/docs/en/desktop) |
| Agent sees rendered UI | Yes, a built-in browser | Yes, a Preview pane that checks changes automatically | 2026-12, [Built-in browser](https://claude.com/docs/cowork/built-in-browser.md), [Claude Code Desktop](https://code.claude.com/docs/en/desktop) |

## Setup

### Cowork

- Give Cowork its own working folder with a `CLAUDE.md` that describes the project. _Source: [Cowork safety](https://claude.com/docs/cowork/safety.md)._
- To use skills, turn on **Code execution and file creation**. Then upload skills in **Customize > Skills**.

### Code tab

- Put skills in `.claude/skills/<name>/`.
- Claude Code reads `AGENTS.md` only when no `CLAUDE.md` exists. This playbook's `CLAUDE.md` imports `AGENTS.md`, so Claude Code reads both. _Source: [Memory](https://code.claude.com/docs/en/memory)._
- To keep parallel work apart, turn on **Worktree** before you start a session.
- To show the prototype in the Preview pane, set its dev server and port in `.claude/launch.json`.

## Tips

- In Cowork, set connectors that can change things to **Always ask**. _Source: [Cowork safety](https://claude.com/docs/cowork/safety.md)._
- Keep the desktop app open while Cowork uses its built-in browser, even for tasks in the cloud. _Source: [Claude support](https://support.claude.com/en/articles/15520349)._
- After you build a UI from a Figma mock, verify it with Claude Code's browser connection. _Source: [Claude in Chrome](https://code.claude.com/docs/en/chrome)._

## Host notes collected from other pages

- [Goal](../patterns/goal.md): `/goal` in Claude Code and the Code tab.
- [Loop](../patterns/loop.md): Claude Code's `/loop` reruns a prompt on a timer.
- [Agent team](../patterns/agent-team.md): Claude Code's agent files, and its experimental "agent teams" feature, which the desktop app doesn't offer.
- [Fan-out](../patterns/fan-out.md): turn on **Worktree** for each attempt's session.
- [Verification](../patterns/verification.md): the Preview pane and the built-in browser.
- [Choosing a model](../fundamentals/choosing-a-model.md): `opusplan`, `/effort`, and a model per role in agent files.
- [Authoring a skill](../fundamentals/authoring-a-skill.md): `disable-model-invocation` also stops a skill from being preloaded into subagents.
- [Test a skill before the team adopts it](../plays/test-a-skill-before-the-team-adopts-it.md): turn a skill off with `skillOverrides`, or let the skill-creator plugin run the comparison.

## Limits and workarounds

- Unverified for Cowork: `/goal`, reading `AGENTS.md`, and choosing a model per subagent.
- Unverified for the Code tab: reading `AGENTS.md` on its own. Keep the `CLAUDE.md` import.

## Sources

- [Use Claude Code Desktop](https://code.claude.com/docs/en/desktop), checked 2026-12.
- [Get started with Claude Cowork](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork), checked 2026-12.
- Other pages linked above, checked 2026-12.
