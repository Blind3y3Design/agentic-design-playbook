---
title: Skills
type: index
level: 101
status: draft
hosts: all
skills: [adversarial-design-review, arena, council, domain-modeling, frontend-design, next-step, principle-prove-it-works, unslop, website-access]
updated: 2026-12-18
---

# Skills

A skill is a folder that contains a `SKILL.md` in the [Agent Skills](https://agentskills.io/specification) format. A host loads a skill when it's relevant or when you invoke it by name.

Each folder here holds these files:

- `SKILL.md`, the skill for hosts that read skill folders, plus any companion files it links to.
- `FIGMA-SKILL.md`, when the skill needs a single-file [Figma edition](#figma-editions).
- `README.md`, the playbook's page about the skill.
- A license file, when someone else wrote the skill.

| Skill | What it makes an agent do | Invoked | Files beyond `SKILL.md` |
| --- | --- | --- | --- |
| [adversarial-design-review](adversarial-design-review/README.md) | Review designs against goals and criteria, and separate confirmed failures from missing evidence | By name or by the host | `references/`, `examples/`, `FIGMA-SKILL.md` |
| [agent-flow](agent-flow/README.md) | Work in the team's working style for a whole task: standing rules, principles, a matching play, autonomy limits, and a reply with evidence | By name only | `agents/`. Needs the principle skills beside it |
| [arena](arena/README.md) | Run an arena: several attempts, a judge, a base, and grafts | By name only | `agents/` |
| [council](council/README.md) | Run a council: put one decision to five seats with different lenses, judge the candidates blind, and write a verdict | By name only | `agents/` |
| [domain-modeling](domain-modeling/README.md) | Settle vocabulary and record it in a glossary | By name or by the host | Two format files, `agents/` |
| [frontend-design](frontend-design/README.md) | Give UI a deliberate visual direction instead of a templated default | By name or by the host | None |
| [next-step](next-step/README.md) | Suggest one thing to try with an agent and explain why it fits your design task | By name or by the host | None |
| [principle-prove-it-works](principle-prove-it-works/README.md) | Check the real artifact before reporting success | By name or by the host | None |
| [prototype](prototype/README.md) | Build a throwaway prototype to settle one design decision, and recommend a direction | By name or by the host | None |
| [technical-writing](technical-writing/README.md) | Write and edit guidance and documentation to a layered standard: one mode per document, plain sentences, unambiguous instructions | By name only | None |
| [unslop](unslop/README.md) | Remove AI writing patterns from any writing, including UI copy and other non-technical prose | By name only | None |
| [website-access](website-access/README.md) | Check what loads in a browser and report what remains unverified for each URL | By name or by the host | None |

"By the host" means the host may load the skill on its own when the task matches the skill's description. Hosts differ in how reliably they load skills on their own. When a skill matters, invoke it by name.

### Principles

A [principle](../GLOSSARY.md#working-styles) is a skill that states one rule of judgment and the situation it applies to. The [agent-flow](agent-flow/README.md) working style reads each one when its situation comes up. You can also invoke one on its own. The 12 principles below load by name only, and each folder has an `agents/` folder for Codex. [principle-prove-it-works](principle-prove-it-works/README.md), in the table above, is also one of agent-flow's principles. The host can load it on its own, so it has no `agents/` folder.

| Principle | Applies when |
| --- | --- |
| [principle-experience-first](principle-experience-first/README.md) | Scope or product tradeoffs |
| [principle-exhaust-the-design-space](principle-exhaust-the-design-space/README.md) | A new interaction with no precedent in the product |
| [principle-smallest-change](principle-smallest-change/README.md) | Sizing a change, or tempted to add a component, variant, or property |
| [principle-subtract-before-you-add](principle-subtract-before-you-add/README.md) | Adding to a file, flow, or library |
| [principle-redesign-from-first-principles](principle-redesign-from-first-principles/README.md) | A new requirement for an existing flow |
| [principle-question-the-premise](principle-question-the-premise/README.md) | Two or more fixes for the same problem have failed |
| [principle-automate-repeated-work](principle-automate-repeated-work/README.md) | Work you would otherwise repeat by hand |
| [principle-model-the-domain](principle-model-the-domain/README.md) | The same decision shows up in many places |
| [principle-separate-before-sharing](principle-separate-before-sharing/README.md) | Several agents work in one file |
| [principle-check-as-you-go](principle-check-as-you-go/README.md) | A sweep across many screens or components |
| [principle-show-dont-ask](principle-show-dont-ask/README.md) | Tempted to ask about work you can undo |
| [principle-make-lessons-stick](principle-make-lessons-stick/README.md) | The same correction comes up a second time |

> **Host note: Codex.** Codex ignores `disable-model-invocation`, the frontmatter field that makes a skill "by name only". It may load those skills on its own. To keep a skill to by-name only in Codex, add `agents/openai.yaml` to its folder, with `allow_implicit_invocation: false` under `policy`. arena, agent-flow, council, and the 12 principle skills listed under Principles have one. technical-writing and unslop don't, so Codex may load them on its own, which is fine for those two. _Checked 2026-12. Sources: [Build skills](https://learn.chatgpt.com/docs/build-skills), [Codex skill model](https://github.com/openai/codex/blob/d5532b08a11d1af132be7c9e268511aac65172a8/codex-rs/skills/src/model.rs)._

## Install the skills

Skills run with the agent's full permissions. Read a skill before you install it.

### Hosts that read skills from a project folder

Copy the skill's whole folder, not only `SKILL.md`, into the project's skills folder. Commit the folder so the team shares the skill. The copy includes any `FIGMA-SKILL.md` in the folder. These hosts read only `SKILL.md` and ignore `FIGMA-SKILL.md`.

| Host | Project skills folder | Personal skills folder |
| --- | --- | --- |
| VS Code with Copilot | `.github/skills/`, `.claude/skills/`, or `.agents/skills/` | `~/.copilot/skills/` |
| GitHub Copilot app | `.agents/skills/` or `.claude/skills/` | `~/.agents/skills/` |
| Claude Desktop, Code tab | `.claude/skills/` | `~/.claude/skills/` |
| Codex | `.agents/skills/` | `~/.agents/skills/` |

Or run the [skills CLI](https://github.com/vercel-labs/skills) from the root of the project you want the skills in. The CLI lists the skills, asks which to install, detects your hosts, and copies the skills you chose into each host's folder:

```bash
npx skills add "<path to this playbook>"
```

To see what the CLI finds without installing anything, add `--list`. When you run the CLI from this folder, it finds every skill above.

### Hosts that take uploads

| Host | How | Limit |
| --- | --- | --- |
| Claude Desktop, Cowork | **Customize > Skills > Upload skill** | A ZIP, a `.skill` file, or a single `.md` file. **Code execution and file creation** must be on. |
| Figma agent and Figma Make | In the prompt box, **Skills > Add skill > Upload a file** | One `.md` file per skill, with no companion folders |

For Figma, if a skill has a `FIGMA-SKILL.md`, upload that file. Otherwise, upload `SKILL.md` as it is. Single-file skills work as they are: arena, council, frontend-design, next-step, principle-prove-it-works, prototype, technical-writing, unslop, and website-access. A skill with companion files and no `FIGMA-SKILL.md`, such as domain-modeling, can't run in Figma.

## Figma editions

An edition is a single-file version of a skill, adapted for a host that accepts only one file per skill. Figma is that host today, so each edition is a `FIGMA-SKILL.md` kept beside the `SKILL.md` it adapts:

```text
skills/<name>/
├── SKILL.md         the skill, for hosts that read skill folders
├── references/      companion files SKILL.md links to
└── FIGMA-SKILL.md   the same skill in one file, with companion content inlined
```

`SKILL.md` is the source. When it or its companion files change, update `FIGMA-SKILL.md` in the same change. Install either `SKILL.md` or `FIGMA-SKILL.md` in a host, never both.

| Skill | Figma edition |
| --- | --- |
| [adversarial-design-review](adversarial-design-review/README.md) | [FIGMA-SKILL.md](adversarial-design-review/FIGMA-SKILL.md) |

## Add a skill

Follow the steps in [AGENTS.md](../AGENTS.md#skills).

## Sources

- [Agent Skills specification](https://agentskills.io/specification), checked 2026-12.
- [Agent Skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference), VS Code docs, checked 2026-12.
- [Customize the GitHub Copilot app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app), GitHub Docs, checked 2026-12.
- [Use Claude Code Desktop](https://code.claude.com/docs/en/desktop), Claude Code docs, checked 2026-12.
- [Use skills in Claude](https://claude.com/docs/skills/how-to.md), Claude docs, checked 2026-12.
- [Build skills](https://learn.chatgpt.com/docs/build-skills), OpenAI's Codex documentation, checked 2026-12.
- [Create and manage custom skills in Figma](https://help.figma.com/hc/en-us/articles/40283639496599-Create-and-manage-custom-skills-in-Figma), Figma Help Center, checked 2026-12.
