---
title: website-access
type: skill
level: 101
status: draft
hosts: all
skills: [website-access, principle-prove-it-works]
updated: 2026-12-18
---

# website-access

Makes an agent check whether the content you need appears in a browser before it describes a page or compares sites.

## When to use it

Use it when you want to inspect a live design, compare sites, or find out which links the agent can open. A direct request can fail even when the page works in a browser.

Your host can load the skill when you ask about a site. To be sure, invoke it by name.

## How to invoke it

```text
/website-access Open [parts search URL] and [rental search URL].
Leave both tabs open. On each page, tell me where the active filters
appear relative to the results.
```

The agent checks a fresh screenshot for each layout. If it sees the filters but the results keep loading, it reports what it can see. The position of the filters relative to the results stays unverified.

The agent retries a stalled page at most once, and only if the page is read-only and reusable. It skips links that could take an action or work only once, such as an unsubscribe link.

## How it fits with patterns and plays

The skill applies [verification](../../patterns/verification.md) to websites. Like [principle-prove-it-works](../principle-prove-it-works/README.md), it checks the artifact itself. Without a browser, the agent can report text it reads in a direct request, but it can't verify the layout.

## Files

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | The instructions the agent follows |

## Credit and license

Original to this playbook.
