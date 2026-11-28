# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Quiz 0002 (O4, workflows versus agents) was written on 2026-11-27, ahead of any lesson on O4; not yet taken.
  Source: Anthropic, "Building effective agents", https://www.anthropic.com/engineering/building-effective-agents
- Misconception ids first used in key 0002 (possible mistakes, not yet seen in Riley's work):
  M7: using a model, tools, several steps or a model-picked branch is what makes something an agent (rather than the model directing the steps).
  M8: an agent is the better choice because it is more advanced, even when the steps are known in advance.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
