# Agentic Design Playbook

How our design team works with agents, from first principles to deep dives, in whichever host each designer prefers.

## What this is

- **For designers on the team.** It assumes design experience, not engineering experience.
- **Not tied to one host.** Every page works in VS Code, the GitHub Copilot app, Claude Desktop, Figma, or another host. Where a host behaves differently, a host note says so.
- **A living document.** It grows as we learn. [CHANGELOG.md](CHANGELOG.md) lists what's new.

Words like *host*, *play*, *fan-out*, and *swarm* have precise meanings here. They're defined in [GLOSSARY.md](GLOSSARY.md), which also maps host commands such as Copilot's `/fleet` to playbook terms.

## Start here

If you have a design task in mind, [next-step](skills/next-step/README.md) suggests one thing to try with an agent and explains why.

1. [Agentic workflows 101](fundamentals/agentic-workflows-101.md)
2. [GLOSSARY.md](GLOSSARY.md)
3. [Loop](patterns/loop.md), [Goal](patterns/goal.md), and [Verification](patterns/verification.md)
4. [Fan-out](patterns/fan-out.md), then the [Arena](patterns/arena.md) deep dive
5. Try a play: [Explore directions with an arena](plays/explore-directions-with-an-arena.md)

## How it's organized

| Folder | What's in it |
| --- | --- |
| [fundamentals/](fundamentals/README.md) | Ideas to understand first |
| [patterns/](patterns/README.md) | Reusable arrangements of agents and checks that work for any design job |
| [plays/](plays/README.md) | One design job, start to finish |
| [skills/](skills/README.md) | Skills to install in your host, each with a page explaining it, and a `FIGMA-SKILL.md` single-file edition where Figma needs one |
| [hosts/](hosts/README.md) | What differs in each host, and a capability matrix |
| [templates/](templates/) | Starting points for new pages |
| [inbox/](inbox/README.md) | Findings waiting to be sorted |
| [scripts/](scripts/) | Automated checks for the playbook's links, vocabulary, and structure |

Each page records its level (101, intermediate, or deep dive) and its status: a stub is an outline, a draft is written but not yet reviewed, and a reviewed page has been approved by a designer.

## Catalog

### Fundamentals

| Page | Level | Status |
| --- | --- | --- |
| [Agentic workflows 101](fundamentals/agentic-workflows-101.md) | 101 | draft |
| [Anatomy of a setup](fundamentals/anatomy-of-a-setup.md) | 101 | stub |
| [Context and prompting](fundamentals/context-and-prompting.md) | 101 | stub |
| [Permissions and safety](fundamentals/permissions-and-safety.md) | 101 | stub |
| [Choosing a model](fundamentals/choosing-a-model.md) | intermediate | draft |
| [Authoring a skill](fundamentals/authoring-a-skill.md) | intermediate | draft |

### Patterns

| Page | Level | Status |
| --- | --- | --- |
| [Loop](patterns/loop.md) | 101 | draft |
| [Verification](patterns/verification.md) | 101 | draft |
| [Goal](patterns/goal.md) | intermediate | draft |
| [Autonomous run](patterns/autonomous-run.md) | intermediate | draft |
| [Fan-out](patterns/fan-out.md) | intermediate | draft |
| [Swarm](patterns/swarm.md) | intermediate | draft |
| [Agent team](patterns/agent-team.md) | intermediate | draft |
| [Review](patterns/review.md) | intermediate | stub |
| [Arena](patterns/arena.md) | deep-dive | draft |
| [Council](patterns/council.md) | deep-dive | stub |

### Plays

| Page | Level | Status |
| --- | --- | --- |
| [Explore directions with an arena](plays/explore-directions-with-an-arena.md) | intermediate | draft |
| [Review concepts before handoff](plays/review-concepts-before-handoff.md) | intermediate | stub |
| [Review screens with a swarm](plays/review-screens-with-a-swarm.md) | intermediate | stub |
| [Edit UI copy](plays/edit-ui-copy.md) | 101 | stub |
| [Explain how a flow or library works](plays/explain-how-a-flow-or-library-works.md) | 101 | draft |
| [Restructure components without visual changes](plays/restructure-components-without-visual-changes.md) | intermediate | draft |
| [Pause and resume long work](plays/pause-and-resume-long-work.md) | intermediate | draft |
| [Test a skill before the team adopts it](plays/test-a-skill-before-the-team-adopts-it.md) | deep-dive | draft |

### Skills

| Skill | What it makes an agent do | Invoked |
| --- | --- | --- |
| [adversarial-design-review](skills/adversarial-design-review/README.md) | Review designs against goals and criteria, and separate confirmed failures from missing evidence | By name or by the host |
| [agent-flow](skills/agent-flow/README.md) | Work in the team's working style for a whole task: standing rules, principles, a matching play, autonomy limits, and a reply with evidence | By name only |
| Principles: [experience first](skills/principle-experience-first/README.md), [exhaust the design space](skills/principle-exhaust-the-design-space/README.md), [smallest change](skills/principle-smallest-change/README.md), [subtract before you add](skills/principle-subtract-before-you-add/README.md), [redesign from first principles](skills/principle-redesign-from-first-principles/README.md), [question the premise](skills/principle-question-the-premise/README.md), [automate repeated work](skills/principle-automate-repeated-work/README.md), [model the domain](skills/principle-model-the-domain/README.md), [separate before sharing](skills/principle-separate-before-sharing/README.md), [check as you go](skills/principle-check-as-you-go/README.md), [show, don't ask](skills/principle-show-dont-ask/README.md), [make lessons stick](skills/principle-make-lessons-stick/README.md) | Apply one rule of judgment when its situation comes up. agent-flow reads them | By name only |
| [arena](skills/arena/README.md) | Run an arena: several attempts, a judge, a base, and grafts | By name only |
| [council](skills/council/README.md) | Run a council: put one decision to five seats with different lenses, judge the candidates blind, and write a verdict | By name only |
| [domain-modeling](skills/domain-modeling/README.md) | Settle vocabulary and record it in a glossary | By name or by the host |
| [frontend-design](skills/frontend-design/README.md) | Give UI a deliberate visual direction instead of a templated default | By name or by the host |
| [next-step](skills/next-step/README.md) | Suggest one thing to try with an agent and explain why it fits your design task | By name or by the host |
| [principle-prove-it-works](skills/principle-prove-it-works/README.md) | Check the real artifact before reporting success | By name or by the host |
| [prototype](skills/prototype/README.md) | Build a throwaway prototype to settle one design decision, and recommend a direction | By name or by the host |
| [technical-writing](skills/technical-writing/README.md) | Write and edit guidance and documentation to a layered standard: one mode per document, plain sentences, unambiguous instructions | By name only |
| [unslop](skills/unslop/README.md) | Remove AI writing patterns from any writing, including UI copy and other non-technical prose | By name only |
| [website-access](skills/website-access/README.md) | Check what loads in a browser and report what remains unverified for each URL | By name or by the host |

To install them, see [Install the skills](skills/README.md#install-the-skills).

### Hosts

| Host | Status |
| --- | --- |
| [VS Code](hosts/vs-code.md) | draft |
| [GitHub Copilot app](hosts/github-copilot-app.md) | draft |
| [Claude Desktop](hosts/claude-desktop.md) | draft |
| [Figma](hosts/figma.md) | draft |
| [Codex](hosts/codex.md) | draft |

Compare them in the [capability matrix](hosts/README.md#capability-matrix).

## Contributing

- **Have a finding?** Drop it in [inbox/](inbox/README.md). Any format works.
- **Writing a page?** Start from [templates/](templates/) and follow [AGENTS.md](AGENTS.md). Most hosts load AGENTS.md automatically, and [CLAUDE.md](CLAUDE.md) points Claude hosts to it.
- **Using a new word?** Check [GLOSSARY.md](GLOSSARY.md) first. New terms are settled with the [domain-modeling](skills/domain-modeling/README.md) skill before they're written down.
- **Reviewed a draft?** Change its `status` to `reviewed`. Only designers do this.
- **Before you commit,** run `python3 scripts/check.py`. To run it on every commit, enable the hook once with `git config core.hooksPath .githooks`.

## Credits

Some skills are written by other people and kept here as owned copies, each with its original license:

- `domain-modeling` by Matt Pocock, MIT.
- `arena`, `principle-prove-it-works`, `prototype`, and `technical-writing`, adapted from pstack by Lauren Tan, MIT.
- `agent-flow` and its 12 `principle-` skills, adapted from pstack's poteto-mode by Lauren Tan, MIT.
- `unslop` by Lauren Tan, from pstack, MIT.
- `frontend-design` by Anthropic, Apache 2.0.

`adversarial-design-review`, `council`, `next-step`, and `website-access` are original to this playbook. `council` follows the LLM Council method by Andrej Karpathy, and its five lenses come from the LLM Council skill by Ole Lehmann.
