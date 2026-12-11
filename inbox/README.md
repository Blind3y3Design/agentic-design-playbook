---
title: Inbox
type: index
level: 101
status: draft
hosts: all
skills: []
updated: 2026-12-11
---

# Inbox

The inbox holds findings that don't have a place in the playbook yet. A finding might be a tip from a crit, a host feature you just noticed, a prompt that worked, or a link worth reading.

## Adding a finding

Add one file per finding, named `YYYY-MM-DD-short-slug.md`. Any format is fine. A useful finding says:

- what you saw or tried
- which host and model, if it matters
- a link or screenshot, if you have one

## Triage

An agent that maintains the playbook, or a designer, uses the table in [`AGENTS.md`](../AGENTS.md#where-content-goes) to move each finding to where it belongs. In the same change, whoever moves the finding adds a [CHANGELOG](../CHANGELOG.md) entry and deletes the inbox file.
