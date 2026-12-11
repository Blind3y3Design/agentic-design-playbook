---
title: Swarm
type: pattern
level: intermediate
status: draft
hosts: all
skills: []
updated: 2026-12-11
---

# Swarm

In a swarm, several agents split one large task into parts and work on them in parallel to finish faster. The agents all do the same kind of job, even when an orchestrator splits the work.

## When to use it

Use a swarm for large jobs that divide into independent parts of the same kind:

- Reviewing 40 screens for accessibility issues, 5 screens per agent.
- Writing alt text for 200 images in a content library.
- Applying a token rename across 30 component files.
- Documenting every variant of every component in a library.

## When not to use it

- **The parts depend on each other.** For example, you can't design screen 3 until screen 2 is settled.
- **The job is small.** Splitting work and merging results costs time.
- **The parts must look like one designer made them.** Each agent makes its own small choices. If you need a coherent result, give every agent a shared spec and examples, or do the job in one session.
- **The agents need different jobs.** That's an [agent team](agent-team.md).

## How it works

Either the designer or an [orchestrator](../GLOSSARY.md) agent splits the work into batches. Each agent gets the same instructions and one batch, and returns its results in an agreed format. Then the results are merged.

```mermaid
flowchart TB
  J[Large task] --> O[Split into batches]
  O --> S1[Agent: screens 1-5]
  O --> S2[Agent: screens 6-10]
  O --> S3[Agent: screens 11-15]
  S1 & S2 & S3 --> M[Merge in one format]
  M --> V[Spot-check across batches]
```

### Swarm or agent team?

Ask whether the agents have distinct jobs. If every agent does the same job on a different part, it's a swarm, even with an orchestrator. If each agent has its own role, such as researcher, layout designer, and copywriter, it's an agent team.

## How to run it

1. **Confirm that the parts are independent.**
2. **Write one shared set of instructions and one format for the results**, so the merge is mechanical. Include two or three worked examples, so every agent makes the same judgment calls.
3. **Size the batches** so each one fits comfortably in a single agent's context.
4. **Run the batches.** In a host that supports subagents, start one subagent per batch. Otherwise, run the batches one after another.
5. **Merge the results, then spot-check** a few items from every batch for consistency.

## Host notes

> **Host note: GitHub Copilot.** `/fleet` runs a swarm. Copilot calls a swarm a "fleet". See [host commands](../GLOSSARY.md#host-commands-and-labels) in the glossary. Copilot gives separate parts of the task to subagents that work in parallel, then combines what they return. The `/fleet` command works best on a plan you have already approved. Switch to plan mode, approve the plan, then send `/fleet implement the plan`. To give one part to a specialist, name a custom agent in the prompt. For example, send `/fleet Review every screen. Use the @a11y-checker agent for contrast.` That part then becomes a role in an [agent team](agent-team.md). In Copilot CLI, `/tasks` lists each subagent's work. From the command line, `--fleet` runs the prompt you give it in "fleet mode", the same as starting that prompt with `/fleet`. In the Copilot app, `/fleet` can't use attachments or file references in the message yet. Instead, put the batch list and shared instructions in files in the project, and name their paths in the message. _Checked 2026-12. Sources: [Speeding up task completion with /fleet](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/speed-up-task-completion), [Copilot CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference), [app changelog](https://github.com/github/app/blob/main/changelog.md)._

> **Host note: Figma.** Neither Figma agent documents subagents, so a swarm runs as one batch after another in separate chats. _Checked 2026-12. Source: [Figma agent](https://help.figma.com/hc/en-us/articles/37998629035799-Work-with-the-Figma-agent-in-design-files)._

## Pitfalls

- **Uneven judgment.** One agent flags an issue that another agent doesn't. Calibrate with worked examples.
- **Two agents editing one file.** Give each agent files or pages nobody else touches.
- **Missing batches.** Before you merge, check that every batch has reported back.
- **Cost and rate limits.** Many agents at once can hit a host's limits.

## Related

- Glossary: [Swarm, Agent team, Orchestrator, Subagent](../GLOSSARY.md)
- Patterns: [Agent team](agent-team.md), [Fan-out](fan-out.md)
- Plays: [Review screens with a swarm](../plays/review-screens-with-a-swarm.md)
