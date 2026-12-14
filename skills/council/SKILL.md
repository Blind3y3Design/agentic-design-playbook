---
name: council
description: "Council: put one design decision to five seats that each argue from a different lens, have judges score the candidates blind against a rubric, and write a verdict that separates agreement from disagreement. Runs on one model or several. Use only when the designer asks to council a decision ('council this', 'put it to the council', /council)."
disable-model-invocation: true
---

# Council

Put one decision to five seats. Each seat argues from a different lens. Judges score the candidates blind against a rubric. You write a verdict that says where the seats agree, where they disagree, what to decide, and what to do first.

Track the five phases as a checklist before launching anything (use your host's todo tool if it has one): Frame, Fan out, Judge blind, Write the verdict, Check the verdict.

## What a council is for

A council decides a question before an artifact exists, when being wrong is costly and the options are open. "Should onboarding be a checklist or a guided tour?" is a council question.

Send other requests elsewhere, and say so in one line:

- **The designer wants to know what is weak in an existing design, or which of several existing designs is strongest.** That is a review. Use the **adversarial-design-review** skill if it is installed.
- **The designer wants an artifact made.** Use the **arena** skill if it is installed.
- **The question has one checkable answer.** Answer it.

## Host modes

Pick the mode from what your tools can actually do, and name it to the designer in one line:

- **Parallel**: you can spawn subagents. Each seat and each judge runs in its own subagent, with its own context.
- **Sequential**: you cannot spawn subagents (Figma's agent and Figma Make today). You write the candidates yourself, one at a time. Independence is weaker because you write candidate 2 with candidate 1 in context. There are no judges and no second verdict. Record all three limits in the run note.

## Phase A: Frame

Every seat gets the same question, so the question is the **contract**.

1. State the decision as one neutral question. Name the options if the designer named them, and what is at stake. Add no opinion of your own. If you cannot name the options or the stakes, ask the designer one question and wait.
2. Gather the grounding: the files, frames, research, and constraints the decision depends on. Start with what the designer pointed to, then the instructions files the host always loads. Read only what bears on this decision. Write a short grounding summary: the stage of the work, the users, the constraints, and any numbers.
3. Derive the **rubric**: 3-5 concrete, gradeable criteria that a good decision must meet. "Works for users" is not gradeable. "A user with no saved searches can finish the first one without leaving the page" is. The rubric is your tool and the judges' tool. Seats see only the question and the grounding.
4. Seat the lenses (see **The five lenses**) and assign a model to every seat and judge (see **Choosing models**).
5. Tell the designer the framed question and the rubric before you fan out. If you are already asking them about models, ask in the same message whether to change either one.

Done when the question, the grounding summary, the rubric, every seat's lens and model, and every judge's model are written down.

## The five lenses

A lens is the fixed angle a seat argues from. Each seat gets exactly one.

1. **Contrarian.** Assumes the favored option fails and looks for how. Names the weakest assumption, the user it fails, and the state nobody designed for.
2. **First principles.** Sets the options aside and asks what problem the decision is meant to solve. Says so when the question is the wrong question.
3. **Expansionist.** Asks what the decision makes possible if it works better than expected. Leaves risk to the Contrarian.
4. **Outsider.** Reads the question as someone with no history on the product and none of the team's vocabulary. Flags every term and assumption that needs inside knowledge. Give this seat the question and the options only. Withhold the grounding summary, so the lens is real. In sequential mode you cannot withhold it, so write this candidate from the question alone.
5. **Executor.** Asks whether the team can build and ship it, and what it costs in components, states, and time. Names the first step.

The lenses oppose each other in pairs: Contrarian against Expansionist, and First principles against Executor. The Outsider checks what the other four take for granted.

The designer can replace a lens or add one. Keep at least three seats, and keep one lens that argues against the favored option.

## Choosing models

The designer selects the models. Your job is to show them what is actually available and record their choice. A council on one model is a complete run, not a fallback.

1. **Use a standing choice if one exists.** Check the designer's request first, then the instructions files the host always loads (such as `AGENTS.md` or `CLAUDE.md`), for lines like these:
   ```
   council seats: <model>, <model>
   council judges: <model>, <model>
   ```
   `inherit-parent` as an entry means the model you are running on. If those lines are missing and the arena skill's `arena runners:` and `arena cross-judge pool:` lines exist, offer those models as the default in step 3.
2. **Otherwise, discover what's available.** Read the model values your subagent tool accepts: its parameter schema or enum, a models list command, or a model picker in the host. Offer only models you have confirmed. If you cannot detect any, ask the designer to name the models they have access to. If the host does not let you set a model per subagent, every seat and judge runs on `inherit-parent`. Tell the designer this and skip the question.
3. **Ask the designer** to choose the models for the seats and for the judges. Use your host's question tool if it has one. Otherwise ask in chat and wait for the answer. Offer a recommended default: every model family you confirmed (a family is the provider, such as Claude, GPT, Gemini, or Grok), because seats on different families do not share the same gaps. If the host sets reasoning effort per subagent, include effort in the choice, defaulting to the highest available level.
4. **Offer once to save** the choice as the two lines above in the project's instructions file, so later runs skip the question. Write the lines only if the designer says yes.

The number of models sets the rest:

| Models chosen | Seats | Judges | Second verdict |
| --- | --- | --- | --- |
| One | Every seat runs on it | Two judges on it | A fresh subagent on it |
| Two or more | Deal the models across the seats in rotation: seat 1 gets model 1, seat 2 gets model 2, and wrap around | One judge per model | A subagent on a family different from yours, or on a different model if there is one family |

Record which model each seat got. If spawning rejects a model, run that seat or judge on the closest available model from the same family, and say so.

## Phase B: Fan out

**Parallel:** launch every seat at once, in the background if your host supports it. Give each seat this prompt:

```
You hold one seat on a council. Argue from this lens and no other:

<lens name and description>

The decision:
<framed question>

Grounding:
<grounding summary. For the Outsider: "None. Answer from the question alone.">

Write your candidate in this format, in under 200 words:

Claim: one sentence that says what to decide.
Reasons: up to three. Tie each one to something in the question or the grounding.
What would change my mind: one piece of evidence.

Argue your lens fully. Do not balance it. Other seats cover the other angles.
Do not name your lens or your model. Add no preamble.
```

The fixed format matters. It makes the candidates comparable, and it keeps a judge from guessing the lens or the model from the voice.

**Sequential:** write each candidate in turn, in the same format. Finish one before you start the next.

If a seat produces nothing, carry on without it and record the dropout. If fewer than three candidates remain, tell the designer and ask whether to continue.

Done when every seat has either delivered a candidate or been recorded as a dropout.

## Phase C: Judge blind

Label the candidates A, B, C, and so on, in random order. Keep the table of letter, lens, and model to yourself. Remove any lens or model name a seat left in its candidate.

Spawn the judges from the table in **Choosing models**, all at once. Instruct each judge not to edit anything, and use a read-only agent type if the host has one. Keep the letters fixed, and give each judge the candidates in a different order, so that no candidate is always read first. Give each judge this prompt:

```
You are a judge on a council. Edit nothing.

The decision:
<framed question>

Grounding:
<grounding summary>

Rubric:
<numbered criteria>

These candidates were written independently. One was written without the grounding, on purpose.

Candidate <letter>:
<candidate>

Report four things, in under 300 words. Refer to candidates by letter.

1. For every candidate and every criterion, what happens if the designer follows the candidate's claim: Meets, Partly, Fails, or Not shown.
2. The strongest candidate, and why.
3. The candidate with the biggest gap, and what it misses.
4. What every candidate missed.
```

**Sequential:** there are no judges, so record "no judges: host has no subagents" and score with extra strictness in Phase D.

Done when every judge has either reported or been recorded as a dropout.

## Phase D: Write the verdict

Read every candidate end to end, with the lens and model of each restored. Score each candidate against the rubric yourself, criterion by criterion. Then read the judges' reports. Where a judge's score differs from yours, read the candidate again before you decide.

Write the verdict in five parts:

1. **Where the seats agree.** Points that two or more seats reached independently. Agreement between seats on different models is the stronger signal, so say which it is. With one model, say that the lenses converged, not that independent models did.
2. **Where the seats disagree.** State both sides and name the evidence that would settle it. Do not average them.
3. **What the judges caught.** Gaps that no seat raised, and gaps the judges found in the strongest candidate.
4. **The recommendation.** One option, checked against every rubric criterion. You can side with one seat against the rest when its reasons are stronger. Say why. If the evidence cannot separate the options, do not force a pick. Name the smallest test that would decide.
5. **The first step.** One action. When the recommendation is a test, the test is the first step.

**Parallel:** while you write, spawn the second-verdict subagent from the table in **Choosing models**. Give it the question, the grounding summary, the rubric, the lettered candidates, the judges' reports, and the five-part format. Do not give it your verdict, the letter table, or your conversation with the designer. It writes its own verdict from the same material, without knowing what the designer hopes to hear.

## Phase E: Check the verdict

Compare the two verdicts.

- **Same recommendation.** The recommendation is confirmed. Add any point the second verdict caught to parts 1-3.
- **Different recommendations.** Do not merge them. Either one of you is biased or the rubric was ambiguous. Give the designer both recommendations and the reason they split.

**Sequential:** there is no second verdict. Record that. If the designer wants one, give them the question, the rubric, and the candidates to run in another model or host.

Then check the facts. A candidate can misstate the grounding. For every fact the recommendation depends on, read it in the source file or frame, not in a candidate. Mark anything you cannot find as an assumption. Apply the **principle-prove-it-works** skill if it is installed.

## Artifacts

Give the designer the verdict in chat, as five headed parts, followed by a short run note. The run note records the mode, the lens and model in each seat, the judges' models, any dropouts, whether the two verdicts agreed, and the assumptions.

Save the candidates and the judges' reports only when the designer asks, in a location they name.

---

Original to this playbook. The method follows [LLM Council](https://github.com/karpathy/llm-council) by Andrej Karpathy. The five lenses come from the [LLM Council skill](https://github.com/aiwithremy/claude-skills-llm-council) by Ole Lehmann.
