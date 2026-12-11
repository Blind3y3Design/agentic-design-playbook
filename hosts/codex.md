---
title: Codex
type: host
level: intermediate
status: stub
hosts: [codex]
skills: []
updated: 2026-12-11
---

# Codex

OpenAI's coding agent, which runs in its own app, an editor extension, and the command line. The playbook mentions it for its goals feature.

## Outline

- At a glance table, from the [host template](../templates/host.md).
- Goals: `/goal` keeps a thread working toward an outcome within a budget, and can be paused, resumed, or cleared. The working model decides for itself when the goal is complete, with no separate judge. Source: [Using Goals in Codex](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex) and the [Codex source](https://github.com/openai/codex), checked 2026-12.
- Skills: reads `.agents/skills/`. Unverified for Codex outside VS Code.
- Host notes collected from other pages: [Goal](../patterns/goal.md).

## Open questions

- Does anyone on the team use Codex directly, or only through VS Code?
