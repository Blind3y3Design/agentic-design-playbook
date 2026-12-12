# AGENTS.md

Instructions for agents that maintain and extend this playbook. Designers reading the playbook should start at [README.md](README.md).

## What this repository is

A playbook that shows a design team how to work with agents, from 101 concepts to deep dives. It doesn't depend on any one host: the main text of every page works in any host, and anything true of only one host goes in a host note. The playbook grows over time as designers add findings, so prefer extending an existing page over starting a new one.

The readers are designers. Assume they know design well and engineering less well. Use design examples (frames, flows, components, UI copy) unless a page is about code.

## Read before you write

1. [GLOSSARY.md](GLOSSARY.md), every time. The playbook's words are settled there.
2. This file.
3. `docs/adr/`, if it exists, before you change something a recorded decision covers.
4. The template in [templates/](templates/) for the page type you are writing.

## Vocabulary

- Use the glossary's terms. Never use a word listed under `_Avoid_` in playbook prose. The one exception is quoting a host's own name for a command or feature: write it in quotes or code, as in `Copilot calls it a "fleet"` or `` run `/fleet` ``, then use the glossary term.
- When a host's command or feature name uses an `_Avoid_` word, or uses a playbook term with a different meaning, add it to "Host commands and labels" in the glossary with the playbook term it maps to.
- "User" means the end user of the product being designed. The person directing agents is the designer.
- "Tool" means an action a host lets an agent take. The app an agent runs in is a host.
- When a new term comes up, or someone uses a term in a way that conflicts with the glossary, load [skills/domain-modeling/SKILL.md](skills/domain-modeling/SKILL.md) and follow it. Settle the term with the designer before you write it down, and write it to `GLOSSARY.md` the moment it is settled. Don't invent vocabulary the designer hasn't agreed to.
- `GLOSSARY.md` holds definitions and nothing else: no steps, no history, and no host details outside "Host commands and labels". A good edit leaves it shorter as often as longer.
- General AI terms (context window, token, MCP) stay out of the glossary. Explain them where they are used.

## Where content goes

| If the new content is | Put it in | Start from |
| --- | --- | --- |
| An idea a designer needs to understand first | [fundamentals/](fundamentals/) | [templates/concept.md](templates/concept.md) |
| A reusable arrangement of agents and checks that works for any design job | [patterns/](patterns/) | [templates/pattern.md](templates/pattern.md) |
| One design job done from start to finish | [plays/](plays/) | [templates/play.md](templates/play.md) |
| Instructions an agent loads and follows | [skills/](skills/) | [templates/skill-page.md](templates/skill-page.md) |
| Something true of only one host | A host note on the relevant page, mirrored in [hosts/](hosts/) | [templates/host.md](templates/host.md) for a new host |
| A raw finding nobody has sorted yet | [inbox/](inbox/) | Any format |

If an existing page already covers the subject, extend it. Split a page when it starts covering two ideas.

## Page conventions

Every page in `fundamentals/`, `patterns/`, `plays/`, and `hosts/`, plus `inbox/README.md` and every `README.md` in `skills/`, starts with this frontmatter. Root files, `templates/`, findings in `inbox/`, and a skill's `SKILL.md`, `FIGMA-SKILL.md`, and companion files don't.

| Field | Values |
| --- | --- |
| `title` | Matches the page's H1 |
| `type` | `concept`, `pattern`, `play`, `host`, `skill`, or `index` |
| `level` | `101`, `intermediate`, or `deep-dive` |
| `status` | `stub`, `draft`, or `reviewed` |
| `hosts` | `all`, or a list of host slugs |
| `skills` | A list of skill folder names, or `[]` |
| `updated` | Date of the last substantive edit, `YYYY-MM-DD` |

Host slugs: `vs-code`, `github-copilot-app`, `claude-desktop`, `figma`, `codex`.

- Keep the template's section order. Delete optional sections that would be empty.
- One H1 per page. Sentence case for every heading.
- File names are kebab-case. Pattern pages are named after the glossary term (`patterns/fan-out.md`).
- Use relative links. Link a pattern, play, or skill on its first mention in a page.
- Mermaid diagrams are welcome when an arrangement is hard to describe. Keep them to about 12 nodes with short labels.

### Status

- `stub`: frontmatter, an H1, a one-sentence summary, an `## Outline` list, and `## Open questions`. Nothing else.
- `draft`: written, but the designer hasn't approved it.
- `reviewed`: the designer has read and approved it. Only the designer sets this. If you make a substantive change to a reviewed page, set it back to `draft` and say so in your report. Ask before you remove content from a reviewed page.

## Host notes

The main text of a page names a capability ("a host that can start subagents"), never a product. Detail that is true of only one host goes in a host note:

```md
> **Host note: Figma Make.** One or two sentences about what differs. _Checked 2026-12. Source: [title](https://example.com)._
```

- Every host note has a checked date and a source link. If you can't find a source, write `_Reported 2026-12, unverified._` instead.
- Add a one-line entry for every host note to the "Host notes collected from other pages" list on `hosts/<host>.md`.
- Host features change fast. When you edit a page whose host note was checked more than six months ago, check it again or flag it in your report.
- To add a host, copy [templates/host.md](templates/host.md) to `hosts/<slug>.md`, add a column to the matrix in [hosts/README.md](hosts/README.md), and add the slug to the list above.

## Writing style

Pick the skill by the kind of writing:

| Writing | Skills |
| --- | --- |
| Guidance and documentation: every playbook page, skill pages, templates, the glossary, and the CHANGELOG | [technical-writing](skills/technical-writing/SKILL.md), which also applies [unslop](skills/unslop/SKILL.md) |
| Interface writing: UI copy in examples, such as labels, errors, and empty states | [unslop](skills/unslop/SKILL.md), plus the writing guidance in [frontend-design](skills/frontend-design/SKILL.md) |
| Other non-technical prose, such as a moodboard summary or a message to the team | [unslop](skills/unslop/SKILL.md) |

On playbook pages, the page template decides the structure. Keep each section to one Diátaxis mode rather than splitting the page.

In short: one thought per sentence, sentence-case headings, "you" and the present tense, commands for steps, plain words, active voice, and real names for things. No em dashes, semicolons, "etc.", Latin abbreviations, "please", decorative emoji, filler, or generic conclusions. Name the mechanism or the number instead of describing a feeling.

## Adding or changing content

1. Read [inbox/](inbox/) for findings related to your change.
2. Find the content's home with the table above.
3. Copy the template, fill in the frontmatter, and set `status`.
4. Check every term against the glossary. Settle new terms with domain-modeling.
5. Add host notes with sources.
6. Update the folder's `README.md` index and the catalog in the root [README.md](README.md).
7. Add an entry to [CHANGELOG.md](CHANGELOG.md) under today's date.
8. Delete any inbox files you processed, in the same change.
9. Run the checks under "Verification".

## Skills

For when to create a skill, and how to write and test one, see [Authoring a skill](fundamentals/authoring-a-skill.md). This section covers the files and steps specific to this playbook.

Each skill lives in `skills/<name>/`:

| File | What it is |
| --- | --- |
| `SKILL.md` | The skill, for hosts that read skill folders. The source of truth. |
| Companion files, such as `references/` | Files `SKILL.md` links to |
| `FIGMA-SKILL.md` | The Figma edition: the same skill in one self-contained file, for Figma, which accepts one file per skill. Only when `SKILL.md` has companion files or needs Figma-specific guidance. |
| `README.md` | The playbook's page about the skill |
| `LICENSE` or `LICENSE.txt` | The original license, when someone else wrote the skill |

- The frontmatter `name` in `SKILL.md` and `FIGMA-SKILL.md` matches the folder name. That name becomes the skill's slash command.
- Skills are copies this playbook owns. Nothing syncs them from their original authors. Edit a skill only when the designer asks.
- Skill files follow the glossary too, wherever a word carries the glossary's meaning. Keep a word that means something else: "user" for the end user of a design stays "user".
- Keep credit lines and license files intact. When you change a skill someone else wrote, say so in the "Credit and license" section of its `README.md`. `frontend-design` is Apache 2.0, which requires a notice in each changed file: keep the notice at the end of its `SKILL.md`.
- `FIGMA-SKILL.md` has no links to companion files. Inline what it needs. When `SKILL.md` or a companion file changes, update `FIGMA-SKILL.md` in the same change. For adversarial-design-review, keep the decision rules, criterion statuses, severity and confidence definitions, finding schema, and all reference tables in step with `SKILL.md` and its `references/` folder.
- If another host ever needs its own single-file edition, name it the same way: `<HOST>-SKILL.md`, beside `SKILL.md`.
- A designer installs `SKILL.md` or `FIGMA-SKILL.md` in a host, never both. Hosts that read skill folders ignore `FIGMA-SKILL.md`.
- To add a skill: create the folder and `SKILL.md`, write `README.md` from [templates/skill-page.md](templates/skill-page.md), add a row to [skills/README.md](skills/README.md) and the root README, add a CHANGELOG entry, then run `python3 scripts/check.py --skills` to confirm the skills CLI finds it.

## Decisions

You can suggest a decision record (ADR) when you think one would help a future reader. Suggest one only when the decision passes all three tests in [skills/domain-modeling/ADR-FORMAT.md](skills/domain-modeling/ADR-FORMAT.md): it is hard to reverse, it would surprise a reader without the context, and it came from a real trade-off. Say which decision you'd record and why it passes, then write it only if the designer agrees.

- ADRs live in `docs/adr/`, numbered `0001-slug.md`, `0002-slug.md`, and so on, in the format in ADR-FORMAT.md. Create the folder with the first one.
- Record decisions that shape the playbook from here on. Don't record how the playbook was first set up.
- A rule agents follow every time belongs in this file, not in an ADR. An ADR records why a decision went the way it did.

## Verification

Apply [skills/principle-prove-it-works/SKILL.md](skills/principle-prove-it-works/SKILL.md): check the real files, not your memory of writing them. Before you report a change as done, run:

```bash
python3 scripts/check.py
```

It checks, and lists each problem it finds:

- Every relative link and `#anchor` resolves.
- Every page that needs frontmatter has all the fields, with allowed values, a title that matches its H1, and known host slugs and skills. Stubs have only "Outline" and "Open questions".
- Pages designers read have no em dashes, en dashes, curly quotes, semicolons, "etc.", Latin abbreviations, "(s)", or "please" in their prose.
- Prose uses no `_Avoid_` word from the glossary. It skips code, links, quoted host names, host notes, and `hosts/` pages, and words with an ordinary second meaning, listed in the script.
- Every host note has a date, and a source or "unverified".
- Folder indexes and the root README list every page, with its current level and status.
- Every skill has `SKILL.md` and `README.md` with matching names, a license when someone else wrote it, and catalog entries. Every `FIGMA-SKILL.md` has a matching name, no links to companion files, and a catalog entry.
- Glossary terms are defined once, each with a definition.

Add flags when they apply. Both need Node:

- `--mermaid` when you add or change a diagram. It renders every diagram.
- `--skills` when you add, rename, or remove a skill. It confirms the skills CLI finds exactly the skill folders.

The same checks run before each commit once the hook is enabled (`git config core.hooksPath .githooks`), and in [.github/workflows/check.yml](.github/workflows/check.yml) when the repository has a GitHub remote. If you change `scripts/check.py`, add or update a test in `scripts/test_check.py` and run `python3 -m unittest discover -s scripts`.

Check by hand what the script can't: whether CHANGELOG reflects the change, whether each word in the "ordinary second meaning" list is used correctly, and whether host notes are still current. Report anything you couldn't check.

## Don't

- Don't add build tools, site generators, or dependencies without the designer asking. Keep `scripts/` to the Python standard library. When you add a convention a script can check, add the check and a test for it.
- Don't set `status: reviewed`.
- Don't copy host documentation wholesale. Summarize it and link to it.
- Don't put host-specific detail in the main text of a page.
