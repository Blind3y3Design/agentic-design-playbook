# AGENTS.md

Instructions for agents that maintain and extend this playbook. Designers reading the playbook should start at [README.md](README.md).

## What this repository is

A playbook that shows a design team how to work with agents, from 101 concepts to deep dives. It doesn't depend on any one host: the main text of every page works in any host, and anything true of only one host goes in a host note. The playbook grows over time as designers add findings, so prefer extending an existing page over starting a new one.

The readers are designers. Assume they know design well and engineering less well. Use design examples (frames, flows, components, UI copy) unless a page is about code.

## Read before you write

1. [GLOSSARY.md](GLOSSARY.md), every time. The playbook's words are settled there.
2. This file.
3. [docs/adr/](docs/adr/) before you restructure folders or change how skills are kept.
4. The template in [templates/](templates/) for the page type you are writing.

## Vocabulary

- Use the glossary's terms. Never use a word listed under `_Avoid_` in playbook prose. The one exception is quoting a host's own label: write `Copilot calls this a "fleet"`, then use the glossary term.
- "User" means the end user of the product being designed. The person directing agents is the designer.
- "Tool" means an action a host lets an agent take. The app an agent runs in is a host.
- When a new term comes up, or someone uses a term in a way that conflicts with the glossary, load [skills/domain-modeling/SKILL.md](skills/domain-modeling/SKILL.md) and follow it. Settle the term with the designer before you write it down, and write it to `GLOSSARY.md` the moment it is settled. Don't invent vocabulary the designer hasn't agreed to.
- `GLOSSARY.md` holds definitions and nothing else: no host details, no steps, no history. A good edit leaves it shorter as often as longer.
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

Every page in `fundamentals/`, `patterns/`, `plays/`, `hosts/`, and `inbox/`, and every `README.md` in `skills/`, starts with this frontmatter. Root files, `templates/`, `editions/`, `docs/adr/`, and a skill's `SKILL.md` and companion files don't.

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

Follow the rules in [skills/unslop/SKILL.md](skills/unslop/SKILL.md) for every page you write or edit. In short: sentence-case headings, no em dashes, no decorative emoji, straight quotes, plain words, active voice, and no filler or generic conclusions. Name the mechanism or the number instead of describing a feeling.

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

- Each skill lives in `skills/<name>/`. `SKILL.md` and its companion files are the instructions. `README.md` is the playbook's page about the skill. Skills by other authors keep a `LICENSE` file.
- The frontmatter `name` in `SKILL.md` matches the folder name.
- Skills are owned copies ([ADR 0002](docs/adr/0002-skills-are-owned-copies.md)). Edit a `SKILL.md` only when the designer asks. Keep credit lines and license files intact.
- The glossary governs `README.md` pages. A `SKILL.md` keeps its own wording until the designer decides to change it.
- An edition lives at `editions/<host>/<name>/SKILL.md`. It is one self-contained file with the same frontmatter `name` and a line naming its canonical skill. Update an edition in the same change as its canonical skill.
- For the adversarial-design-review edition, keep the decision rules, criterion statuses, severity and confidence definitions, finding schema, and all reference tables in step with the canonical skill and its `references/` folder.
- A designer installs a skill or its edition in a host, never both.
- To add a skill: create the folder and `SKILL.md`, write `README.md` from [templates/skill-page.md](templates/skill-page.md), add a row to [skills/README.md](skills/README.md) and the root README, add a CHANGELOG entry, then run `npx skills add . --list` to confirm the skill is found.

## Decisions

Record a decision in `docs/adr/` only when it is hard to reverse, surprising without context, and the result of a real trade-off. Use the format in [skills/domain-modeling/ADR-FORMAT.md](skills/domain-modeling/ADR-FORMAT.md). Offer an ADR to the designer; don't write one on your own.

## Verification

Apply [skills/principle-prove-it-works/SKILL.md](skills/principle-prove-it-works/SKILL.md): check the real files, not your memory of writing them. Before you report a change as done, confirm:

- Every relative link you added resolves to a file that exists.
- Every page you touched has complete frontmatter.
- Prose outside `skills/*/SKILL.md`, companion files, and `editions/` has no em dashes and no `_Avoid_` words, apart from quoted host labels.
- Folder indexes, the root README catalog, and CHANGELOG reflect the change.

Report anything you couldn't check.

## Don't

- Don't add build tools, site generators, or CI without the designer asking.
- Don't set `status: reviewed`.
- Don't copy host documentation wholesale. Summarize it and link to it.
- Don't put host-specific detail in the main text of a page.
