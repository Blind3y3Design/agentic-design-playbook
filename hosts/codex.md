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
- Goals: `/goal` keeps a thread working toward an outcome within a token budget, and can be paused, resumed, or cleared. The agent doing the work checks its own goal with a completion audit, and marks it blocked only after the same blocker repeats for three turns. There is no separate judge. Source: [Using Goals in Codex](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex) and the [Codex goal continuation instructions](https://github.com/openai/codex/blob/main/codex-rs/ext/goal/templates/goals/continuation.md), checked 2026-12.
- Skills: reads `.agents/skills/`. Unverified for Codex outside VS Code.
- Host notes collected from other pages: [Goal](../patterns/goal.md).

## Open questions

- Does anyone on the team use Codex directly, or only through VS Code?
