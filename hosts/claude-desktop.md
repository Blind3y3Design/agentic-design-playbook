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

Claude Desktop has two places where agents work. Cowork carries out tasks across files, apps, and the web. The Code tab runs Claude Code, so Claude Code features documented for the command line mostly apply there too.

## At a glance

| Capability | Cowork | Code tab | Checked |
| --- | --- | --- | --- |
| Starts subagents | Yes, it splits work into parallel parts | Yes | 2026-12, [Get started with Cowork](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork), [Claude Code Desktop](https://code.claude.com/docs/en/desktop) |
| Model choice per subagent | Unverified | No setting in the app. Agent files in `.claude/agents/` set a model in Claude Code | 2026-12, same sources and [Subagents](https://code.claude.com/docs/en/sub-agents) |
| Loads skills from | Uploads and skills synced to your Claude account. It doesn't read `~/.claude/` | `.claude/skills/` in the project, `~/.claude/skills/` | 2026-12, [Use skills](https://claude.com/docs/skills/how-to.md), [Claude Code Desktop](https://code.claude.com/docs/en/desktop) |
| One file per skill | No. A ZIP, a `.skill` file, or a single `.md` | No | 2026-12, same sources |
| Instructions file it reads | `CLAUDE.md` in the working folder | `CLAUDE.md` | 2026-12, same sources |
| Goal feature | Unverified | `/goal`, judged by a separate model | 2026-12, [Keep Claude working toward a goal](https://code.claude.com/docs/en/goal) |
| Plans before acting | Shows a plan for you to review. Manual mode asks before actions | Plan mode | 2026-12, same sources |
| Works without per-step approval | Auto, or Skip all approvals | Auto, or Bypass permissions | 2026-12, [Cowork safety](https://claude.com/docs/cowork/safety.md), [Claude Code Desktop](https://code.claude.com/docs/en/desktop) |
| Agent sees rendered UI | Yes, a built-in browser | Yes, a Preview pane that checks changes automatically | 2026-12, [Built-in browser](https://claude.com/docs/cowork/built-in-browser.md), [Claude Code Desktop](https://code.claude.com/docs/en/desktop) |

## Setup

### Cowork

- Give Cowork its own working folder with a `CLAUDE.md` describing the project. _Source: [Cowork safety](https://claude.com/docs/cowork/safety.md)._
- Upload skills in Customize > Skills. Skills need "Code execution and file creation" turned on.

### Code tab

- Put skills in `.claude/skills/<name>/`.
- Claude Code reads `AGENTS.md` only when no `CLAUDE.md` exists. This playbook's `CLAUDE.md` imports `AGENTS.md`, so both are read. _Source: [Memory](https://code.claude.com/docs/en/memory)._
- Turn on Worktree before starting a session to keep parallel work apart.
- Set the prototype's dev server and port in `.claude/launch.json` so the Preview pane can show it.

## Tips

- In Cowork, set connectors that can change things to "Always ask". _Source: [Cowork safety](https://claude.com/docs/cowork/safety.md)._
- Cowork's built-in browser needs the desktop app open, even for tasks running in the cloud. _Source: [Claude support](https://support.claude.com/en/articles/15520349)._
- Claude Code's docs list "build a UI from a Figma mock, then verify it in the browser" as a use for its browser connection. _Source: [Claude in Chrome](https://code.claude.com/docs/en/chrome)._

## Host notes collected from other pages

- [Goal](../patterns/goal.md): `/goal` in Claude Code and the Code tab.
- [Loop](../patterns/loop.md): Claude Code's `/loop` reruns a prompt on a timer.
- [Agent team](../patterns/agent-team.md): Claude Code's agent files, and its experimental "agent teams" feature, which the desktop app doesn't offer.
- [Fan-out](../patterns/fan-out.md): turn on Worktree for each attempt's session.
- [Verification](../patterns/verification.md): the Preview pane and the built-in browser.

## Limits and workarounds

- Unverified for Cowork: `/goal`, reading `AGENTS.md`, and choosing a model per subagent.
- Unverified for the Code tab: reading `AGENTS.md` on its own. Keep the `CLAUDE.md` import.

## Sources

- [Use Claude Code Desktop](https://code.claude.com/docs/en/desktop), checked 2026-12.
- [Get started with Claude Cowork](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork), checked 2026-12.
- Other pages linked above, checked 2026-12.
