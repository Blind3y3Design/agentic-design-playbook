---
title: Skills
type: index
level: 101
status: draft
hosts: all
skills: [adversarial-design-review, arena, domain-modeling, frontend-design, principle-prove-it-works, unslop]
updated: 2026-12-11
---

# Skills

A skill is a folder containing a `SKILL.md` in the [Agent Skills](https://agentskills.io/specification) format, which a host loads when it's relevant or when invoked by name. Each folder here holds the skill's files and a `README.md` page about it.

| Skill | What it makes an agent do | Invoked | Files beyond `SKILL.md` |
| --- | --- | --- | --- |
| [adversarial-design-review](adversarial-design-review/README.md) | Review designs against goals and criteria, separating confirmed failures from missing evidence | By name or by the host | `references/`, `examples/` |
| [arena](arena/README.md) | Run an arena: several attempts, a judge, a base, and grafts | By name only | None |
| [domain-modeling](domain-modeling/README.md) | Settle vocabulary and record it in a glossary | By name or by the host | Two format files, `agents/` |
| [frontend-design](frontend-design/README.md) | Give UI a deliberate visual direction instead of a templated default | By name or by the host | None |
| [principle-prove-it-works](principle-prove-it-works/README.md) | Check the real artifact before reporting success | By name or by the host | None |
| [unslop](unslop/README.md) | Remove AI writing patterns from text | By name only | None |

"By the host" means the host may load the skill on its own when the task matches the skill's description. Hosts do this unevenly, so invoke a skill by name when it matters.

## Install the skills

Skills run with the agent's full permissions. Read a skill before you install it.

### Hosts that read skills from a project folder

Copy the skill's whole folder, not only `SKILL.md`, into the project's skills folder, and commit it so the team shares it.

| Host | Project skills folder | Personal skills folder |
| --- | --- | --- |
| VS Code with Copilot | `.github/skills/`, `.claude/skills/`, or `.agents/skills/` | `~/.copilot/skills/` |
| GitHub Copilot app | `.agents/skills/` or `.claude/skills/` | `~/.agents/skills/` |
| Claude Desktop, Code tab | `.claude/skills/` | `~/.claude/skills/` |

Or use the [skills CLI](https://github.com/vercel-labs/skills) from the root of the project you want the skills in. It lists the skills, asks which to install, detects your hosts, and copies them into each host's folder:

```bash
npx skills add "<path to this playbook>"
```

Add `--list` to see what it finds without installing anything. Run from this folder, it finds the six skills above.

### Hosts that take uploads

| Host | How | Limit |
| --- | --- | --- |
| Claude Desktop, Cowork | Customize > Skills > Upload skill | A ZIP, a `.skill` file, or a single `.md` file. "Code execution and file creation" must be on. |
| Figma agent and Figma Make | In the prompt box, Skills > Add skill > Upload a file | One `.md` file per skill, with no companion folders |

For Figma, single-file skills upload as they are: arena, frontend-design, principle-prove-it-works, and unslop. Skills with companion files need an [edition](#editions).

## Editions

An edition is a single-file version of a skill, adapted for a host that accepts only one file per skill. Install either the skill or its edition in a host, never both.

| Edition | Canonical skill | Host |
| --- | --- | --- |
| [adversarial-design-review](../editions/figma/adversarial-design-review/SKILL.md) | [adversarial-design-review](adversarial-design-review/README.md) | Figma |

domain-modeling has no edition yet, so it can't keep its format files in Figma.

## Add a skill

Follow the steps in [AGENTS.md](../AGENTS.md#skills).

## Sources

- [Agent Skills specification](https://agentskills.io/specification), checked 2026-12.
- [Agent Skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference), VS Code docs, checked 2026-12.
- [Customize the GitHub Copilot app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app), GitHub Docs, checked 2026-12.
- [Use Claude Code Desktop](https://code.claude.com/docs/en/desktop), Claude Code docs, checked 2026-12.
- [Use skills in Claude](https://claude.com/docs/skills/how-to.md), Claude docs, checked 2026-12.
- [Create and manage custom skills in Figma](https://help.figma.com/hc/en-us/articles/40283639496599-Create-and-manage-custom-skills-in-Figma), Figma Help Center, checked 2026-12.
