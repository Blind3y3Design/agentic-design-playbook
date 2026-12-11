---
title: adversarial-design-review
type: skill
level: intermediate
status: draft
hosts: all
skills: [adversarial-design-review]
updated: 2026-12-11
---

# adversarial-design-review

Makes an agent review one or more designs against goals, acceptance criteria, and evidence. Use it to compare Figma concepts, stress-test flows, identify missing states, and recommend a direction. The review never treats a polished screen as a validated outcome.

**For Figma, use the single-file Figma edition, [FIGMA-SKILL.md](FIGMA-SKILL.md).** It contains the review steps, product checks, technical checks, and optional scoring in one file. The skill's instructions need no companion files.

## What the skill produces

- A scoped recommendation with confidence and explicit conditions.
- Criterion outcomes that separate confirmed failures from missing evidence.
- Findings ranked by severity and tied to frames, components, states, or supplied specifications.
- Relevant usability, accessibility, failure, security, and operational checks.
- Prioritized repairs and validation actions that preserve demonstrated strengths.

Mandatory criteria, called gates, control the decision. An unmet gate prevents advancement. An undemonstrated gate requires a test before approval. Scores can't override either outcome.

## Choose a file

| File | Use when | Files needed |
|---|---|---|
| [FIGMA-SKILL.md](FIGMA-SKILL.md), the Figma edition | Your host accepts only one file per skill | This file only |
| [SKILL.md](SKILL.md) | Your host supports skills whose companion references load only when needed | `SKILL.md` and the whole `references/` folder |

Both files use the same review contract. Install one of them per host, not both. The Figma edition is a bundled adaptation. `SKILL.md` and its references stay the source of truth.

## Figma setup

1. Download the raw Markdown for [FIGMA-SKILL.md](FIGMA-SKILL.md).
2. Import the file through Figma's flow for uploading skills. Follow Figma's requirements for the filename and metadata. This playbook doesn't assume a particular UI or product version.
3. Give the agent access to the relevant frames, components, prototype flows, or descriptions. Supply the goal, the acceptance criteria, and the decision stage.
4. Request a review based on the example below. Check that each finding cites an artifact the agent could inspect.

The review is read-only unless you explicitly request design changes. An inaccessible Figma link doesn't count as inspected evidence. The skill tells the agent to request accessible artifacts instead of inventing their contents.

## Example request

```text
Run a comparative adversarial design review of the accessible frames
"Part Search / Concept A" and "Part Search / Concept B".

Goal: help a customer identify the correct replacement part confidently.
Decision: choose a direction for an interactive prototype, not production.

Acceptance criteria:
C1, gate: the selected machine is visible on every in-scope screen.
C2, gate: labels distinguish verified fit from possible compatibility.
C3, high: changing the machine preserves the search query.
C4, gate: keyboard order and focus restoration are documented.

Scope: search, results, and part details. Checkout is out of scope.
Evidence: the accessible frames and their annotations only; no user research
or implementation test results are supplied.

Inspect each concept independently, then compare. Cite frame names and
states, with node IDs or links when available. Separate confirmed failures
from Not demonstrated behavior. Return a concise recommendation,
criterion matrix, ranked findings, and prioritized repair/validation actions.
Propose a synthesis only if it improves the criteria coherently.
```

Replace the example frame names with your own artifacts. [examples/review-request.md](examples/review-request.md) has more requests and expected behaviors. Those fixtures work with either file. The expected results don't claim that agent testing is complete.

## How it fits with patterns and plays

- It runs the [review](../../patterns/review.md) pattern.
- In an [arena](../../patterns/arena.md), review the combined result against the same criteria before you adopt it.
- Plays that use it: [Explore directions with an arena](../../plays/explore-directions-with-an-arena.md), [Review concepts before handoff](../../plays/review-concepts-before-handoff.md), and [Review screens with a swarm](../../plays/review-screens-with-a-swarm.md).

## Review modes

| Mode | Purpose |
|---|---|
| `criteria` | Assess the supplied acceptance criteria |
| `comparative` | Inspect alternatives independently, then compare |
| `red-team` | Stress failure, abuse, boundary, and recovery scenarios |
| `expansion` | Assess the baseline, then explore adjacent scope |
| `synthesis` | Assess the components, then propose a coherent combination |
| `full` | Apply the criteria plus relevant product and technical dimensions. This mode is the default |

## Recommended inputs

1. Goal or intended outcome
2. Design artifacts
3. Acceptance criteria or requirements
4. Users and priority scenarios
5. Research, analytics, or feedback
6. Constraints and stage of fidelity
7. Desired review mode: criteria, comparative, red-team, expansion, synthesis, or full

## Other hosts

Install this folder in your host's skills folder. See [installing skills](../README.md#install-the-skills). Keep [SKILL.md](SKILL.md) at the root of the folder. Include the whole `references/` folder, because the steps in `SKILL.md` follow relative links into it. The folder also has `FIGMA-SKILL.md`, which hosts that read `SKILL.md` ignore. Verify that the host finds the skill.

## Files

| File | Purpose |
|---|---|
| [SKILL.md](SKILL.md) | The source of truth: the modular review steps and evidence contract |
| [references/product-checks.md](references/product-checks.md) | Product, interaction, and accessibility checks |
| [references/technical-checks.md](references/technical-checks.md) | Architecture, security, concurrency, and operations checks |
| [references/scoring.md](references/scoring.md) | Optional numerical scoring |
| [examples/review-request.md](examples/review-request.md) | Requests and seven behavioral acceptance fixtures |
| [FIGMA-SKILL.md](FIGMA-SKILL.md) | The Figma edition: a self-contained adaptation kept in step with `SKILL.md` |

The rules for keeping an edition in step with its `SKILL.md` are in [AGENTS.md](../../AGENTS.md#skills).

## Evidence and limitations

Expert review is not user validation. Static frames can't establish runtime keyboard behavior, screen-reader behavior, backend correctness, or WCAG conformance. A prototype demonstrates only the interactions the review inspected, not production behavior.

External standards are optional evidence sources, not companion-file dependencies. If the agent can't verify an external source, the review must state that limitation and use the evidence available. Technical dimensions apply only when they're relevant to the supplied design and scope.

The Figma packaging targets the supplied single-file constraint. You still need to verify, in your own Figma setup, that the file imports and behaves correctly at runtime.

## Design decisions

These choices keep the evidence-first review contract and support both modular and single-file hosts.

| Decision | Reason and tradeoff |
|---|---|
| Keep the canonical filename and evidence-first base | Existing installation and product examples depend on them. Keeping the base's safeguards is safer than replacing the base with a shorter but weaker contract. |
| Shorten discovery to distinct trigger branches | Assessment, comparison, stress testing, expansion, and synthesis are different tasks. Repeated synonyms for review, and summaries of the report, add little routing value. |
| Use seven ordered steps with explicit Done conditions | Each step has an observable stopping rule. The rule doesn't force exhaustive narration. |
| Permit clean coverage outcomes | A `No issue found` outcome records the inspected evidence and residual uncertainty. It doesn't require an invented defect. |
| Keep statuses, severity, confidence, citations, and the finding schema together | One evidence contract is easier to maintain. Severity stays separate from confidence. |
| Define gate-to-disposition rules | Partial or failed mandatory criteria block advancement. Undemonstrated gates require validation. Scores can't bypass either rule. The `Combine` disposition describes a proposal, not release approval. |
| Ask only for missing context that would change the decision | Missing criteria alone don't block a review. Labeled derived criteria support a provisional judgment. |
| Load product and technical references conditionally | The agent loads both for a mixed design. An installation must keep the references. |
| Keep scoring outside the default path | Numbers are optional summaries, not evidence or gate overrides. |
| Use a compact report with conditional expansions | Comparison, synthesis, detailed matrices, and expansion get space in the report only when they're relevant. |
| Preserve evidenced strengths, and state contested interpretations in their strongest form | Revisions keep what works, without a fixed quota of strengths or invented details. |
| Add requests with expected results | The fixtures support repeated agent runs. Their existence alone doesn't prove runtime reliability. |
| Inline references in the Figma edition | A single-file host can't follow companion files in the repository. Bundling is a packaging tradeoff, not a new review contract. |
| Add rules for Figma artifacts and access | Inaccessible links and static screens can't prove interaction or backend behavior. A read-only default separates review from implementation. |

These choices apply the [writing-for-agents guidance](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md): explicit completion bounds, conditional disclosure, co-location, concise pointers, and one source of truth. Invocation behavior differs by host. See [skill mechanics](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL-MECHANICS.md) in the same guidance.

## Validation

Structural checks should verify the entry metadata, bounded steps, evidence states, and local links. The `scripts/check.py` script checks the metadata and the local links. It also checks that the edition has no links to companion files. The Figma edition must have no companion-file dependencies, must keep the Decision rules from `SKILL.md`, and must contain all product, technical, and scoring tables.

When `SKILL.md` or its references change, update the matching inline content in [FIGMA-SKILL.md](FIGMA-SKILL.md). Then rerun those parity checks. Keep the Figma-specific artifact guidance intact.

Before you adopt the skill, test its behavior. Run the example fixtures in the intended host, with the chosen file loaded. Repeat the runs if you can. Record invented findings, missing coverage, unsupported dispositions, and unnecessary sections against the expected results. Live user research, implementation tests, and accessibility tests remain separate evidence requirements.

## Credit and license

Original to this playbook.
