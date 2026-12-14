---
title: Codex
type: host
level: 101
status: draft
hosts: [codex]
skills: []
updated: 2026-12-14
---

# Codex

Codex is OpenAI's coding agent. It runs in the ChatGPT desktop app, in the Codex CLI, and in an editor extension. The Codex desktop app has become the ChatGPT desktop app, on macOS and Windows. Codex is a separate view in that app, with its own history.

## At a glance

| Capability | Status | Checked |
| --- | --- | --- |
| Starts subagents | Yes, when you ask for them, or when a project or skill instruction calls for them. Subagents show in the desktop app, the CLI, and the editor extension | 2026-12, [Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents) |
| Model choice per subagent | Yes. Custom agent files in `.codex/agents/` or `~/.codex/agents/` set a model | 2026-12, same source |
| Loads skills from | `.agents/skills/` in each folder from the working folder up to the repository root. Personal skills in `~/.agents/skills/`. Type `$` to mention a skill, or run `/skills` in the CLI | 2026-12, [Build skills](https://learn.chatgpt.com/docs/build-skills) |
| One file per skill | No | 2026-12, same source |
| Instructions file it reads | `AGENTS.md`. First `~/.codex/AGENTS.md`, then one per folder from the repository root down to the working folder. An `AGENTS.override.md` replaces the `AGENTS.md` in its folder | 2026-12, [Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) |
| Goal feature | `/goal`, in the desktop app, the CLI, and the editor extension. The agent doing the work checks its own goal | 2026-12, [Long-running work](https://learn.chatgpt.com/docs/long-running-work), [Using Goals in Codex](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex) |
| Plans before acting | Yes, **Plan** mode, from `/plan` in the CLI. Unverified in the desktop app | 2026-12, [Codex slash commands](https://github.com/openai/codex/blob/d5532b08a11d1af132be7c9e268511aac65172a8/codex-rs/tui/src/slash_command.rs) |
| Works without per-step approval | Yes. With **Default** permissions, Codex edits files and runs commands in the workspace without asking. **Full Access** also skips approval for the network and for files outside the workspace. Switch with `/permissions` | 2026-12, [Agent approvals and security](https://learn.chatgpt.com/docs/agent-approvals-security), [permission presets](https://github.com/openai/codex/blob/d5532b08a11d1af132be7c9e268511aac65172a8/codex-rs/utils/approval-presets/src/lib.rs) |
| Agent sees rendered UI | In the desktop app only. A built-in browser the agent can click, type in, and screenshot. The CLI and the editor extension have no browser | 2026-12, [Browser](https://learn.chatgpt.com/docs/browser) |

## Setup

- Work in the **Codex** view of the ChatGPT desktop app. Its chats stay separate from ChatGPT chats. _Source: [Moving to the new ChatGPT desktop app](https://help.openai.com/en/articles/20001276-moving-to-the-new-chatgpt-desktop-app)._
- Put skills in `.agents/skills/<name>/`. The GitHub Copilot app reads the same folder.
- Codex reads this playbook's `AGENTS.md` directly. It doesn't read `CLAUDE.md` unless you add that name to `project_doc_fallback_filenames` in its config. _Source: [Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)._
- To keep parallel work apart, start each chat in a worktree. You can hand a chat between a worktree and your own checkout later. _Source: [Worktrees](https://learn.chatgpt.com/docs/environments/git-worktrees)._
- In a project with no `AGENTS.md`, run `/init` to draft one.
- In VS Code, Codex is one of the agents that VS Code calls "harnesses". See [VS Code](vs-code.md).

## Tips

- Codex starts subagents only on request. For a [fan-out](../patterns/fan-out.md) or an [arena](../patterns/arena.md), name the subagents in the prompt, such as "start three subagents, one per direction". A skill that tells the agent to start subagents counts as a request. _Source: [Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)._
- Write a goal as an outcome, the evidence that proves it, and the constraints to keep. OpenAI suggests this shape: `/goal <desired end state> verified by <specific evidence> while preserving <constraints>`. _Source: [Using Goals in Codex](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex)._
- A goal doesn't widen what Codex may do. Set permissions before you leave a goal running. _Source: [Long-running work](https://learn.chatgpt.com/docs/long-running-work)._
- To check a prototype, start its dev server and open it in the built-in browser. Leave browser comments on the elements that need changes, then ask Codex to address them. _Source: [Browser](https://learn.chatgpt.com/docs/browser)._

## Host notes collected from other pages

- [Goal](../patterns/goal.md): `/goal` works toward a goal within a token budget. The agent doing the work checks it with a "completion audit".
- [Skills](../skills/README.md): Codex ignores `disable-model-invocation`, so a skill marked "by name only" needs an `agents/openai.yaml` to stay that way.
- [agent-flow](../skills/agent-flow/README.md): agent-flow and its 12 principle skills each have an `agents/openai.yaml` that keeps them to by-name only. Invoke it as `$agent-flow`.
- [arena skill](../skills/arena/README.md): `agents/openai.yaml` keeps it to by-name only. Invoke it as `$arena`.
- [council skill](../skills/council/README.md): `agents/openai.yaml` keeps it to by-name only. Invoke it as `$council`.
- [Choosing a model](../fundamentals/choosing-a-model.md): custom agent files set a model per role.
- [Autonomous run](../patterns/autonomous-run.md): a goal doesn't widen permissions, so set them before you leave.
- [Authoring a skill](../fundamentals/authoring-a-skill.md): `agents/openai.yaml` with `allow_implicit_invocation: false`, and `$name` to invoke a skill.

## Limits and workarounds

- `/goal` has no separate judge. For anything that matters, ask for a read-only subagent that scores the evidence.
- Codex ignores `disable-model-invocation: true` in a `SKILL.md`, so it may load this playbook's by-name-only skills on its own. To prevent that, add `agents/openai.yaml` to the skill folder, with `allow_implicit_invocation: false` under `policy`. _Sources: [Build skills](https://learn.chatgpt.com/docs/build-skills), [Codex skill model](https://github.com/openai/codex/blob/d5532b08a11d1af132be7c9e268511aac65172a8/codex-rs/skills/src/model.rs)._
- The built-in browser is only in the desktop app. To check rendered UI from a CLI session, run `/app` to continue the session in the desktop app.
- Unverified: **Plan** mode in the desktop app. OpenAI's source documents it for the CLI.

## Sources

- [ChatGPT Learn](https://learn.chatgpt.com/docs/agent-configuration/subagents), OpenAI's Codex documentation, pages linked above, checked 2026-12.
- [Moving to the new ChatGPT desktop app](https://help.openai.com/en/articles/20001276-moving-to-the-new-chatgpt-desktop-app), OpenAI Help Center, checked 2026-12.
- [Using Goals in Codex](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex), OpenAI Cookbook, checked 2026-12.
- [openai/codex](https://github.com/openai/codex/tree/d5532b08a11d1af132be7c9e268511aac65172a8) source at commit `d5532b0`, checked 2026-12.
