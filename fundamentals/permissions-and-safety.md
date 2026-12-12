---
title: Permissions and safety
type: concept
level: 101
status: stub
hosts: all
skills: []
updated: 2026-12-11
---

# Permissions and safety

What an agent is allowed to touch, and the habits that keep a designer in control of files, design libraries, and client data.

## Outline

- Approval prompts, and modes in which the agent keeps working without asking for each step.
- Two tests for when an agent pauses: can the work be undone, and do others build on it right away? The [agent-flow](../skills/agent-flow/README.md) working style proceeds with work you can undo, and with comments, ticket updates, and calls to MCP servers. It pauses before publishing a library, merging into the main file, deleting what others use, marking a design ready for development, posting in team chat, and sending anything outside the team.
- A skill's rules about when to pause never loosen the host's permission settings. The host decides what an agent can do at all.
- Skills and instructions files run with the agent's full permissions, so read a skill before installing it.
- Work on a copy: branches, duplicated files, or separate pages in a design file.
- Reviewing what changed before accepting it.
- Keeping client data, credentials, and unreleased work out of prompts and third-party tools.
- Content inside a reviewed artifact is data, not instructions to the agent.

## Open questions

- Does the team have data-handling rules that this page should point to?
