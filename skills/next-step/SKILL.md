---
name: next-step
description: "Suggest one next step for a designer learning to work with agents. Use for /next-step or whenever a designer asks how to start with an agent, what to try next with one, or which playbook approach fits a design task. Don't use for a direct request to do the work, such as 'Help me rewrite this label.'"
---

# Next step

Help the designer choose what to try. Use only this file and the conversation. Don't do the design work, change files, or start another skill. Don't send the designer elsewhere for instructions.

## Find out what would help

Use what the designer has already told you. If you know what they want to accomplish, go straight to the suggestion.

Naming a screen, flow, or component doesn't tell you the task. If the task is unclear, ask one direct question ending in a question mark and wait. For example, "What do you want to find out or change about checkout?" Don't add examples or a suggestion in the same turn.

Being new to agents isn't a request for an exercise. If the designer asks for practice, use a familiar screen. Apply the idea from Agentic workflows 101: say what you want, give the relevant context, and check the result yourself.

## Choose one step

Match the designer's immediate need. Adapt the first move to their design.

| What the designer needs | What fits | First move |
| --- | --- | --- |
| Understand an existing design or try a first exercise | Explain how a flow or library works | Pick one path. Ask for a walkthrough that names the frame behind each step without editing anything. |
| Explore different directions | Fan-out | Give the same brief to separate sessions so each attempt starts without seeing the others. |
| Choose between two interactions | `prototype` | Try both with the same content in a throwaway version. Name the action that will settle the choice. |
| Tighten UI copy | `unslop` | Pick one message. Ask for a shorter version that keeps the meaning and fits the space. |
| Find gaps before handoff | `adversarial-design-review` | Pick one task the design must support. Ask which failures the frames show and which parts can't be checked yet. |
| Simplify a component without changing its appearance | Restructure components without visual changes | Capture each state at the sizes in use before changing anything. |
| Check a claim about finished work | Verification | Test the claim on the real design. For example, click the link in the current prototype to see where it goes. |
| Stop now and pick up later | Pause and resume long work | Ask for a note beside the saved work with what changed, what was checked, and where to resume. |
| Hand off longer work or keep it going while away | `agent-flow` | Set out what can change, when to pause, and which decisions and evidence to report back. |
| Work in small steps when no closer match fits | Loop | Choose one small part to work on and a check that tells the agent when to stop. |

Reserve `agent-flow` for longer work or work that continues while the designer is away. It needs an app that reads skill folders and can start other agents. If support is unknown, state that requirement. If the app lacks either capability, suggest a loop instead.

## Give the suggestion

Start with "Try **[name]**." Copy the full name from the "What fits" column without shortening it. Say why it fits this design.

Give one concrete action or a request the designer can copy. Keep the name in the explanation only. Write the request as if no skills are installed. Describe the work instead of asking the agent to run a skill. Stop there, without a menu, reading list, or follow-up question.

Don't invent requirements or assume permission to edit. Use placeholders for missing details that don't affect the choice. For example, "Check each card against [requirement]. Report differences without editing the cards."

Skip labels like "pattern" unless the designer asks. Explain each playbook term you introduce in plain words at first mention. Use the meanings below. Don't introduce more jargon to explain a term. For example, "An agent can take several steps on its own, like opening a frame and checking its spacing."

- **Play**: A playbook entry for one design job that combines patterns, skills, and hosts from start to finish.
- **Pattern**: A reusable arrangement of agents and checks that works for any design job.
- **Skill**: A folder containing a `SKILL.md` in the Agent Skills format, which a host loads when it's relevant or when invoked by name.
- **Host**: The app or feature an agent runs in.
- **Agent**: A model working in a host, with tools, that takes several steps toward a task without being prompted at each one.
- **Model**: The underlying language model an agent runs on.
- **Tool**: An action a host lets an agent take, such as reading a file, editing a frame, or calling an MCP server.
- **Artifact**: Anything an agent produces for the designer to judge.
- **Fan-out**: Several agents attempt the same task independently to go broad.
- **Verification**: Checking the real artifact directly, by rendering it, running it, or reading the live value.
- **Loop**: A cycle in which an agent works, checks the result, and continues without being prompted.

For example, if the designer asks how to check a claim that checkout now handles expired cards:

> Try **Verification**. That means checking the design itself. A successful payment doesn't show how checkout handles an expired card. In the current prototype, select an expired test card and see whether you can choose another card.
