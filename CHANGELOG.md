# Changelog

What's new in the playbook, newest first. Add an entry for every change a designer would want to know about.

## 2026-12-14

- Added the [council](skills/council/README.md) skill, original to this playbook. It puts one design decision to five seats that each argue from a different lens. Judges score the candidates blind against a rubric, and the agent writes a verdict. It runs on one model or several, and in hosts that can't start subagents.
- Added Council and Lens to the [glossary](GLOSSARY.md). A Seat is now a slot in an arena or a council. The glossary now lists "chair" and "chairman" as words to avoid for Orchestrator.
- Added a stub for the [Council](patterns/council.md) pattern.

## 2026-12-11

- Edited every draft page to the [technical-writing](skills/technical-writing/README.md) standard: one thought per sentence, steps as commands with the condition first, "you" and the present tense, clear pronouns, and UI labels in bold. Sentences over the length limits dropped from 52 to 1, a quoted example. No facts, sources, headings, or examples changed.
- Playbook pages now follow [technical-writing](skills/technical-writing/README.md) for guidance and documentation, and [unslop](skills/unslop/README.md) for interface writing and other non-technical prose. See [Writing style in AGENTS.md](AGENTS.md#writing-style). The automated checks now also catch semicolons, "etc.", Latin abbreviations, "(s)", and "please", and existing pages were fixed to match.
- Added the [technical-writing](skills/technical-writing/README.md) skill, adapted from pstack. It writes and edits documents to a layered standard and applies unslop to each one.
- Added the [prototype](skills/prototype/README.md) skill, adapted from the prototype playbook in pstack's poteto-mode. It builds a throwaway prototype to settle one design decision, compares variants side by side, and recommends a direction.
- Added a "Host commands and labels" section to the [glossary](GLOSSARY.md#host-commands-and-labels) that maps host names such as Copilot's `/fleet`, `/autopilot`, and `/goal` to playbook terms. "Fleet" moved from Agent team to Swarm.
- Changed the [Goal](GLOSSARY.md) definition: a goal can be checked by a separate judge or by the agent doing the work. The [goal pattern](patterns/goal.md) now shows which hosts do which, with new notes for Codex and GitHub Copilot.
- Added a [host note on Copilot's `/fleet`](patterns/swarm.md#host-notes) to the swarm pattern.
- Reworded the copied skills to match the glossary, for example "designer" for the person directing agents and "host" for the app an agent runs in.
- Moved the Figma edition of adversarial-design-review into its skill folder as [FIGMA-SKILL.md](skills/adversarial-design-review/FIGMA-SKILL.md). Every Figma edition now lives beside the `SKILL.md` it adapts. See [Figma editions](skills/README.md#figma-editions).
- Renamed the "Audit screens with a swarm" play to [Review screens with a swarm](plays/review-screens-with-a-swarm.md), to match the glossary.
- Removed the two decision records about the playbook's initial setup. Agents can still suggest new ones for decisions that shape the playbook from here on. See [Decisions in AGENTS.md](AGENTS.md#decisions).
- Added automated checks: `python3 scripts/check.py`, its tests, a pre-commit hook, and a GitHub workflow for when the playbook has a remote. See [Verification in AGENTS.md](AGENTS.md#verification).
- Started the playbook: [README](README.md), [AGENTS.md](AGENTS.md), [GLOSSARY.md](GLOSSARY.md), page [templates](templates/), and an [inbox](inbox/README.md) for new findings.
- Settled the glossary's first terms with the domain-modeling skill, and recorded two decisions.
- Drafted [Agentic workflows 101](fundamentals/agentic-workflows-101.md), the [loop](patterns/loop.md), [goal](patterns/goal.md), [verification](patterns/verification.md), [fan-out](patterns/fan-out.md), [swarm](patterns/swarm.md), and [agent team](patterns/agent-team.md) patterns, the [Arena](patterns/arena.md) deep dive, and the [Explore directions with an arena](plays/explore-directions-with-an-arena.md) play.
- Added six skills with a page each: arena, principle-prove-it-works, domain-modeling, frontend-design, unslop, and adversarial-design-review, plus a single-file Figma edition of adversarial-design-review.
- Added pages for VS Code, the GitHub Copilot app, Claude Desktop, and Figma, a stub for Codex, and a sourced [capability matrix](hosts/README.md#capability-matrix).
- Added stubs for the remaining fundamentals, the review pattern, and three plays.
