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
A single-file version of a skill, adapted for a host that accepts only one file per skill.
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
The completion condition that ends a loop, checked by a judge after each turn.
_Avoid_: objective, stop condition

**Fan-out**:
Several agents attempt the same task independently to go broad.
_Avoid_: parallel attempts, best-of-N

**Swarm**:
Several agents split one large task into parts and work on them in parallel to finish faster. The agents all do the same kind of job, even when an orchestrator splits the work.

**Agent team**:
A group of agents under one orchestrator, each doing a distinct job.
_Avoid_: fleet, crew

**Orchestrator**:
The agent that assigns work to other agents and combines their results.
_Avoid_: lead agent, coordinator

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
One slot in an arena, filled by one model.

**Candidate**:
The artifact one seat produces.

**Rubric**:
A short list of gradeable criteria that defines success for one task.

**Base**:
The candidate chosen as the starting point for the final artifact.

**Graft**:
An idea from a losing candidate, reworked into the base.
