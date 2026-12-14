# Agentic Design Playbook

How a design team works with agents: the people, software, and arrangements involved, and the names this playbook uses for them.

## Language

### Core

**Designer**:
The person who directs agents and owns the outcome.
_Avoid_: user, operator

**Agent**:
A model working in a host, with tools, that takes several steps toward a task without being prompted at each one.
_Avoid_: AI, bot, assistant

**Model**:
The underlying language model an agent runs on.
_Avoid_: AI, engine

**Host**:
The app or feature an agent runs in.
_Avoid_: harness, agent tool, environment, platform

**Tool**:
An action a host lets an agent take, such as reading a file, editing a frame, or calling an MCP server.
_Avoid_: tool (meaning a host)

**Artifact**:
Anything an agent produces for the designer to judge.
_Avoid_: output, deliverable

**Skill**:
A folder containing a `SKILL.md` in the Agent Skills format, which a host loads when it's relevant or when invoked by name.
_Avoid_: prompt, plugin

**Edition**:
A single-file version of a skill, adapted for a host that accepts only one file per skill and kept beside the skill it adapts.
_Avoid_: port, variant

**Instructions file**:
A file a host loads into every session in a project.
_Avoid_: rules file, system prompt

### Playbook structure

**Agentic workflow**:
Any design work in which agents take several steps on the designer's behalf.
_Avoid_: AI workflow

**Play**:
A playbook entry for one design job that combines patterns, skills, and hosts from start to finish.
_Avoid_: workflow, recipe

**Pattern**:
A reusable arrangement of agents and checks that works for any design job.
_Avoid_: technique, strategy

### Patterns

**Loop**:
A cycle in which an agent works, checks the result, and continues without being prompted.
_Avoid_: iteration, autopilot

**Goal**:
The completion condition that ends a loop, checked after each turn by a judge or by the agent doing the work.
_Avoid_: objective, stop condition

**Autonomous run**:
Design work an agent carries out on its own while the designer does something else, ending in the result, a decision log, and a reply the designer can pick up from.
_Avoid_: unattended run, background run

**Fan-out**:
Several agents attempt the same task independently to go broad.
_Avoid_: parallel attempts, best-of-N

**Swarm**:
Several agents split one large task into parts and work on them in parallel to finish faster. The agents all do the same kind of job, even when an orchestrator splits the work.
_Avoid_: fleet

**Agent team**:
A group of agents under one orchestrator, each doing a distinct job.
_Avoid_: crew

**Orchestrator**:
The agent that assigns work to other agents and combines their results.
_Avoid_: lead agent, coordinator, chair, chairman

**Subagent**:
An agent started by another agent, with its own context, that reports back to it.
_Avoid_: sub-agent, child agent, worker

**Judge**:
An agent that scores artifacts against a rubric or goal and edits nothing.
_Avoid_: evaluator, reviewer, grader

**Verification**:
Checking the real artifact directly, by rendering it, running it, or reading the live value.
_Avoid_: QA

**Proxy**:
Evidence that stands in for the real artifact, such as an agent's summary or a cached screenshot.

**Review**:
A structured critique of a design against its goal and criteria that separates confirmed failures from missing evidence.
_Avoid_: critique, audit

### Arena

**Arena**:
A pattern that fans a task out to several seats, judges the candidates against a rubric, picks a base, and grafts the best of the rest into it.

**Seat**:
One slot in an arena or a council, filled by one model.

**Candidate**:
The artifact one seat produces.

**Rubric**:
A short list of gradeable criteria that defines success for one task.

**Base**:
The candidate chosen as the starting point for the final artifact.

**Graft**:
An idea from a losing candidate, reworked into the base.

### Council

**Council**:
A pattern that fans one decision out to several seats, each with its own lens, has judges score the candidates blind against a rubric, and ends in a verdict for the designer.
_Avoid_: war room, panel (meaning a council)

**Lens**:
The fixed angle one council seat argues from.
_Avoid_: advisor, persona (meaning a lens)

### Working styles

**Working style**:
A skill, invoked by name at the start of a task, that holds an agent to standing rules, principles, and limits on acting alone until the task ends.
_Avoid_: mode (meaning a skill), persona

**Standing rule**:
A rule in a working style, written as a situation and an action, that the agent applies every time the situation comes up.
_Avoid_: non-negotiable, hard rule

**Principle**:
A skill that states one rule of judgment and the situation it applies to.
_Avoid_: tenet

**Decision log**:
A file an agent keeps during an autonomous run or other long work, with one row per decision: what it decided, why, the evidence, and the result.
_Avoid_: audit trail, work log

### Host commands and labels

Names hosts give their own commands and features. Several of them use a word this glossary avoids, or use a playbook term with a different meaning. Quote the host's name as written, then use the playbook term.

**`/fleet`** (GitHub Copilot):
A command that runs a swarm. It splits a task into parts and gives each part to a subagent working in parallel.
_Playbook term_: Swarm

**`/autopilot`**, **Autopilot** (GitHub Copilot, VS Code):
A mode in which the agent keeps working without being prompted at each step.
_Playbook term_: Loop

**`/goal`** (Claude Code, GitHub Copilot, Codex):
A command that sets a goal. Claude Code has a separate judge check it. In GitHub Copilot and Codex the agent doing the work checks it. GitHub Copilot calls the goal an "objective".
_Playbook term_: Goal

**`/loop`** (Claude Code):
A command that reruns a prompt on a time interval. It is a schedule, and counts as a loop only when each run checks its result.
_Playbook term_: Loop, only with a check

**Agent teams** (Claude Code):
A feature in which a team lead session assigns work to teammate sessions. It is an agent team when each teammate has a distinct job, and a swarm when they all do the same job.
_Playbook term_: Agent team or Swarm, with the team lead as the Orchestrator

**Evaluator** (Claude Code):
The model that checks a `/goal` condition after each turn.
_Playbook term_: Judge

**Harness** (VS Code):
VS Code's word for which agent runs in its chat: Copilot, Claude, or Codex. VS Code stays the host whichever one runs.
_Playbook term_: Host, for VS Code itself
