---
title: GitHub Copilot app
type: host
level: 101
status: draft
hosts: [github-copilot-app]
skills: []
updated: 2026-12-11
---

# GitHub Copilot app

The GitHub Copilot desktop app runs agent sessions on projects and folders. Each session works in its own copy of the work. The app is built on Copilot CLI, so most CLI features also work in the app.

## At a glance

| Capability | Status | Checked |
| --- | --- | --- |
| Starts subagents | Yes. `/fleet` runs a swarm. It gives parts of a task to subagents that work in parallel | 2026-12, [Slash commands](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/slash-commands), [/fleet](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/speed-up-task-completion) |
| Model choice per subagent | Unverified in the app. The session has a picker for model and effort. Copilot CLI sets models per agent in custom agent files | 2026-12, [Agent sessions](https://docs.github.com/en/copilot/how-tos/github-copilot-app/agent-sessions) |
| Loads skills from | **Customize > Skills**. Project skills in `.agents/skills/` or `.claude/skills/`. Personal skills in `~/.agents/skills/` | 2026-12, [Customize the app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app), [changelog](https://github.com/github/app/blob/main/changelog.md) v1.4.0 |
| One file per skill | No | 2026-12, same source |
| Instructions file it reads | `AGENTS.md` and `CLAUDE.md`, including ones in subfolders | 2026-12, [changelog](https://github.com/github/app/blob/main/changelog.md) v1.5.0 |
| Goal feature | `/goal`, another name for `/autopilot`. The agent doing the work checks its own goal. GitHub documents no separate judge. A goal indicator in the composer shows status, turns, and credits used | 2026-12, [Copilot CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference), [changelog](https://github.com/github/app/blob/main/changelog.md) v1.1.15 |
| Plans before acting | Yes, **Plan** mode, from the mode menu or `/plan` | 2026-12, [Agent sessions](https://docs.github.com/en/copilot/how-tos/github-copilot-app/agent-sessions) |
| Works without per-step approval | Yes, **Autopilot** mode. You set tool permissions separately | 2026-12, same source |
| Agent sees rendered UI | Yes. An integrated browser the agent can click, type in, and screenshot | 2026-12, [Browser use](https://docs.github.com/en/copilot/how-tos/github-copilot-app/browser-use) |

## Setup

- Add the project. To keep parallel work apart, start a session in a new worktree.
- Put skills in `.agents/skills/<name>/`, or manage them in **Customize > Skills**.
- The app reads both `AGENTS.md` and `CLAUDE.md`. This playbook's `CLAUDE.md` points to `AGENTS.md`, so the same instructions may load twice. Loading them twice is harmless.
- Put per-project settings, such as how to start a dev server, in `.github/github-app.yml`.

## Tips

- Start each attempt in a [fan-out](../patterns/fan-out.md) in its own session and worktree. _Source: [Agent sessions](https://docs.github.com/en/copilot/how-tos/github-copilot-app/agent-sessions)._
- Set `auto_open_in_browser: true` and a `server_ready_pattern` in `.github/github-app.yml`. The app then opens a prototype in the integrated browser when its server starts. _Source: [Repository configuration](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)._
- When you ask the agent to test in the browser, give it the URL and the expected outcome. Also give it limits, such as "do not submit real data". _Source: [Browser use](https://docs.github.com/en/copilot/how-tos/github-copilot-app/browser-use)._
- Use Pick & Polish to mark an element or region of the page. Then ask for a change to it. _Source: [changelog](https://github.com/github/app/blob/main/changelog.md) v1.2.0._

## Host notes collected from other pages

- [Goal](../patterns/goal.md): `/goal` starts **Autopilot** with a goal that the agent checks itself. Cap spending with `--max-ai-credits`.
- [Swarm](../patterns/swarm.md): `/fleet` runs a swarm and works best on an approved plan. `/fleet` can't use attachments yet.
- [Fan-out](../patterns/fan-out.md): one session and worktree per attempt.
- [Verification](../patterns/verification.md): the integrated browser lets the agent check rendered UI.
- [Choosing a model](../fundamentals/choosing-a-model.md): pickers for model and reasoning effort, and **Auto** with three tiers.
- [Autonomous run](../patterns/autonomous-run.md): `--max-ai-credits` caps what a run can spend while you're away.

## Limits and workarounds

- Unverified: choosing a model per subagent inside `/fleet`.
- `/goal` has no separate judge. To get a judge, ask the agent for a read-only subagent that scores the evidence.
- For Copilot names that conflict with glossary terms, see [host commands and labels](../GLOSSARY.md#host-commands-and-labels).

## Sources

- [GitHub Copilot app docs](https://docs.github.com/en/copilot/how-tos/github-copilot-app/agent-sessions), pages linked above, checked 2026-12.
- [GitHub Copilot app changelog](https://github.com/github/app/blob/main/changelog.md), checked 2026-12.
