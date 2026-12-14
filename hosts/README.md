---
title: Hosts
type: index
level: 101
status: draft
hosts: all
skills: []
updated: 2026-12-11
---

# Hosts

A host is the app or feature an agent runs in. The patterns and plays in this playbook work in every host. Hosts differ in which capabilities they have. A host's capabilities decide how a pattern runs in that host. For example, an [arena](../patterns/arena.md) runs in parallel mode only in a host that can start subagents.

| Host | Covers | Status |
| --- | --- | --- |
| [VS Code](vs-code.md) | GitHub Copilot in VS Code | draft |
| [GitHub Copilot app](github-copilot-app.md) | The GitHub Copilot desktop app, built on Copilot CLI | draft |
| [Claude Desktop](claude-desktop.md) | Cowork and the Code tab | draft |
| [Figma](figma.md) | The Figma agent and Figma Make | draft |
| [Codex](codex.md) | Codex in the ChatGPT desktop app, the Codex CLI, and the editor extension | draft |

## Capability matrix

Checked 2026-12. Hosts change fast, so each host page has the sources and the date each fact was checked. "Unverified" means no official source was found, not that the capability is missing.

| Capability | VS Code | Copilot app | Cowork | Claude Code tab | Codex | Figma agent | Figma Make |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Starts subagents | Yes | Yes | Yes | Yes | Yes, when asked | Unverified | Unverified |
| Model choice per subagent | Yes, in custom agent files | Unverified | Unverified | No setting in the app | Yes, in custom agent files | No. Figma chooses the model automatically | No. One model per prompt |
| One file per skill | No | No | No | No | No | Yes | Yes |
| Instructions file it reads | `AGENTS.md`, `.github/copilot-instructions.md` | `AGENTS.md`, `CLAUDE.md` | `CLAUDE.md` in the working folder | `CLAUDE.md` | `AGENTS.md` | Unverified | `guidelines/Guidelines.md` |
| Goal feature | "Advanced Autopilot" (experimental), checked by a separate judge | `/goal`, checked by the agent doing the work | Unverified | `/goal`, checked by a separate judge | `/goal`, checked by the agent doing the work | Unverified | Unverified |
| Plans before acting | `/plan` | **Plan** mode, `/plan` | Shows a plan. **Manual** mode asks first | **Plan** mode | **Plan** mode, `/plan`. Unverified in the desktop app | Unverified | **Plan** mode, `/plan` |
| Works without per-step approval | **Autopilot** | **Autopilot** | **Auto**, **Skip all approvals** | **Auto**, **Bypass permissions** | **Default** in the workspace, **Full Access** everywhere | Runs until done. You can **Stop** or **Undo** | Runs until done. **Apply** keeps edits |
| Agent sees rendered UI | Built-in browser tools | Integrated browser | Built-in browser | Preview pane with auto-verify | Built-in browser, in the desktop app only | Unverified | Unverified |

[Install the skills](../skills/README.md#install-the-skills) says where each host loads skills from. When a host's own name for a command or feature conflicts with a playbook term, see [host commands and labels](../GLOSSARY.md#host-commands-and-labels).

## Adding a host

Follow the steps in [AGENTS.md](../AGENTS.md#host-notes).
