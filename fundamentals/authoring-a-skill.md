---
title: Authoring a skill
type: concept
level: intermediate
status: draft
hosts: all
skills: [principle-make-lessons-stick, principle-prove-it-works]
updated: 2026-12-11
---

# Authoring a skill

A [skill](../GLOSSARY.md) packages the method for one kind of job, so an agent can load it whenever that job comes up. This page covers when a skill is the right tool, how to write one, and how to test and share it.

## Why it matters for designers

You already have methods worth repeating: how the team runs a review, how you write empty states, and what you check before handoff. As a skill, a method runs the same way every time, for every designer, without anyone pasting instructions into a chat. A skill is a Markdown file, so you don't need to write code to make one.

## The idea

### What a skill is

A skill is a folder that contains a `SKILL.md` file in the [Agent Skills](https://agentskills.io/specification) format. The file has two parts:

- **The frontmatter**, between two `---` lines at the top. It holds the skill's `name` and a `description` of what the skill does and when to use it.
- **The body**, the instructions the agent follows.

When a session starts, a host reads only the name and description of each installed skill. It loads the full body when a task matches the description, or when you invoke the skill by name. Files beside `SKILL.md`, such as a `references/` folder, load only when the body points the agent to them. A skill can be long without taking up the agent's context window, the amount of text it can hold at once, until it's needed.

### When to create a skill

Put each piece of guidance in the lightest place that does the job.

| Situation | Where it goes |
| --- | --- |
| You'll say it once, for this task | Your message |
| Every session in the project needs it, such as the token names, the library, and the voice | The [instructions file](../GLOSSARY.md) |
| A method you use again and again, but only for one kind of job | A skill |
| A whole design job, with patterns, skills, and checks, written for people to follow | A [play](../plays/README.md) |
| A mistake you've corrected twice | A fix in structure. A skill edit is one option. A component property, a token, or a check may work better |

Create a skill when one of these is true:

- You've pasted the same instructions into a chat three times.
- The team should apply a method the same way, such as a review method or a writing standard.
- The method is too long, or too specific, to load in every session.
- You want a slash command for it.

Don't create a skill in these cases:

- It's a fact about the project. Put it in the instructions file.
- It's a one-off task.
- An existing skill covers it. Extend that skill instead.
- A host feature already does the job.

### What's in a skill folder

```text
empty-states/
├── SKILL.md        the skill: frontmatter and instructions
├── references/     optional files that SKILL.md points to
└── LICENSE         when someone else wrote the skill
```

| Frontmatter field | Required | What it does |
| --- | --- | --- |
| `name` | Yes | Lowercase letters, numbers, and hyphens, up to 64 characters. It matches the folder name and becomes the slash command, such as `/empty-states` |
| `description` | Yes | What the skill does and when to use it, up to 1,024 characters. The host decides whether to load the skill from this field alone |
| `license` | No | The license, when you share the skill or adapt someone else's |
| `metadata` | No | Extra details, such as `upstream`, the address of the skill you adapted |
| `disable-model-invocation` | No | `true` loads the skill only when you invoke it by name. It isn't part of the Agent Skills format, so hosts differ. See the host notes |

### Write the description as a trigger

The description decides whether the skill loads, so write it for the agent:

- Say what the skill does, then when to use it: "Use whenever the designer asks for an empty state, a zero-data screen, or a first-run screen."
- Name the situations in the words designers use. Include requests that don't name the skill's subject directly.
- Write the trigger as an instruction, such as "use whenever", rather than a description of the skill.
- For a skill that loads only by name, say so, such as "Use only when the designer asks for /arena". Also set `disable-model-invocation: true`.

### Write the body

- **Add what the agent lacks.** Skip what any model knows, such as what a button is. Write what it can't guess: your tokens, your review steps, and the mistakes it makes without the skill.
- **Tell it what to do.** Write steps as commands. Explain the reason only when a rule is confusing without one.
- **Give a default, not a menu.** "Use the Core library. Use the Legacy library only for screens that still ship with it." is clearer than a list of equal options.
- **Write rules as a situation and an action.** An agent can act on "UI copy → unslop". It can't act on "be careful with copy". This is the shape of a [standing rule](../GLOSSARY.md#working-styles).
- **List the gotchas.** Often the most useful lines are the surprises, such as "The Card's padding token is `space-300`, not `space-3`."
- **Ask for evidence.** End with how the agent proves the work, such as a screenshot, a link to the frame, or a value read from the file. See [principle-prove-it-works](../skills/principle-prove-it-works/README.md).
- **Point to other skills by name.** Don't copy their content. "Apply unslop to the reply" keeps one source for each method.
- **Keep it short.** Every line competes for the agent's attention. Keep `SKILL.md` under 500 lines. Move long reference material into `references/`, and say when to read each file.

### By name only, or also by the host

A skill loads in one of two ways:

- **By the host, and by name.** The host loads it when a task matches the description. Use this for methods that help whenever they apply, such as a verification check.
- **By name only.** The skill loads only when you invoke it. Use this for methods with side effects, for methods that change how the agent works for a whole task, and for methods some designers don't want. The [agent-flow](../skills/agent-flow/README.md) working style is one.

Hosts load skills on their own unreliably. When a skill matters, invoke it by name.

### Grow it from real corrections

A skill improves from real use, not from guesses:

1. Do a real task with the agent, and correct it as you go.
2. At the end, ask the agent to list your corrections, and any context you supplied that it could have found itself.
3. Keep only what will still be true in six months and would change what a future agent does.
4. Turn each item you keep into a skill edit, or into a fix in structure. See [principle-make-lessons-stick](../skills/principle-make-lessons-stick/README.md).
5. Approve each edit before the agent makes it.

### Test it before you share it

A skill that loads has been found, but that doesn't mean it helped. Run real tasks with the skill and without it, and compare the results blind. [Test a skill before the team adopts it](../plays/test-a-skill-before-the-team-adopts-it.md) covers how.

### Adapt someone else's skill

When you start from another author's skill, take these steps:

- Keep their license file and credit line.
- Record what you changed, and why.
- Change its terms to match the team's glossary.
- Read it before you install it. A skill runs with the agent's full permissions. See [Permissions and safety](permissions-and-safety.md).

## In practice

- **A review method** that every designer runs the same way became [adversarial-design-review](../skills/adversarial-design-review/README.md).
- **A writing standard** for all prose became [unslop](../skills/unslop/README.md), loaded by name only.
- **"Use tokens from the Core library"** applies to every session, so it belongs in the instructions file, not in a skill.
- **A one-off rename of 40 layers** belongs in a message, or in a script the agent writes and can rerun.

Here is a first draft of a small skill:

```markdown
---
name: empty-states
description: "Design an empty state: a zero-data screen, a first-run screen, or a no-results state. Use whenever the designer asks for an empty state or a screen with nothing to show yet."
---

# Empty states

1. Name what's missing and why, in one sentence a user would say.
2. Offer exactly one action that fixes it, as a primary button.
3. Use the EmptyState component from the Core library. Don't build one from frames.
4. Write the copy with unslop. Keep the heading under 40 characters.
5. Render the state at 390 px and 1280 px, and put both screenshots in your reply.

## Gotchas

- Search with no results is a different state. Offer to clear the filters, not to create something.
```

### In this playbook

To add a skill to this playbook, follow the [Skills section of AGENTS.md](../AGENTS.md#skills). In short:

1. Create `skills/<name>/` with a `SKILL.md`. The `name` in its frontmatter matches the folder.
2. Write a `README.md` from the [skill page template](../templates/skill-page.md).
3. When someone else wrote the skill, keep their license file and credit line.
4. Add a single-file [edition](../GLOSSARY.md) only when a host that takes one file per skill needs one. See [Figma editions](../skills/README.md#figma-editions).
5. Add the skill to [skills/README.md](../skills/README.md) and the root README, with a CHANGELOG entry.
6. Run `python3 scripts/check.py --skills` to confirm the skills CLI finds it.

## Host notes

> **Host note: VS Code.** `disable-model-invocation: true` limits a skill to its slash command. `user-invocable: false` does the opposite: it hides the slash command and lets the agent load the skill on its own. _Checked 2026-12. Source: [Agent Skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference)._

> **Host note: Claude Code, including Claude Desktop's Code tab.** `disable-model-invocation: true` keeps the skill out of the agent's view until you invoke it. It also stops the skill from being preloaded into subagents. _Checked 2026-12. Source: [Skills](https://code.claude.com/docs/en/skills)._

> **Host note: Codex.** Codex ignores `disable-model-invocation`. To keep a skill to by-name only, add `agents/openai.yaml` to its folder, with `allow_implicit_invocation: false` under `policy`. Invoke a skill as `$name`. _Checked 2026-12. Sources: [Build skills](https://learn.chatgpt.com/docs/build-skills), [Codex `openai.yaml` reference](https://github.com/openai/codex/blob/d5532b08a11d1af132be7c9e268511aac65172a8/codex-rs/skills/src/assets/samples/skill-creator/references/openai_yaml.md)._

> **Host note: Figma.** Figma takes one Markdown file per skill, with no companion folders. Only the first skill named in a prompt is invoked. Write the trigger as a requirement, such as "use whenever X", so the agent applies the skill reliably. _Checked 2026-12. Source: [Create and manage custom skills in Figma](https://help.figma.com/hc/en-us/articles/40283639496599-Create-and-manage-custom-skills-in-Figma)._

## Common misconceptions

- **"A skill is a saved prompt."** A prompt runs once, when you send it. A skill waits until a task matches its description, or until you invoke it. Then the agent follows it as a method.
- **"More instructions make a better skill."** Every line competes for the agent's attention. Cut any line the agent would get right without it.
- **"The host always loads it when it should."** Hosts load skills on their own unreliably. Invoke a skill by name when it matters.
- **"A skill is safe because it's only text."** It runs with the agent's full permissions. Read a skill before you install it.
- **"A subagent knows the skills I loaded."** Don't assume it. Put what a subagent needs in its brief.

## Related

- Glossary: [Skill, Edition, Instructions file, Principle](../GLOSSARY.md)
- Patterns: [Verification](../patterns/verification.md)
- Plays: [Test a skill before the team adopts it](../plays/test-a-skill-before-the-team-adopts-it.md)
- Skills: [all skills](../skills/README.md), [principle-make-lessons-stick](../skills/principle-make-lessons-stick/README.md)

## Sources

- [Agent Skills specification](https://agentskills.io/specification), checked 2026-12.
- [Best practices for skill creators](https://agentskills.io/skill-creation/best-practices), Agent Skills docs, checked 2026-12.
- [Optimizing skill descriptions](https://agentskills.io/skill-creation/optimizing-descriptions), Agent Skills docs, checked 2026-12.
- [Authoring a skill](https://github.com/cursor/plugins/blob/69cc6836c79e0fe9ec02748f638d76b2caf0f554/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md), a procedure in pstack's poteto-mode, and pstack's [reflect](https://github.com/cursor/plugins/blob/69cc6836c79e0fe9ec02748f638d76b2caf0f554/pstack/skills/reflect/SKILL.md) skill, by Lauren Tan, checked 2026-12.
