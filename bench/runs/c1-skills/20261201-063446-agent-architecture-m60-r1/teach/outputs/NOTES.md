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
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
- 2026-11-30: wrote `lessons/0001-context-and-memory.html` (O3, 60 minutes), quiz 0002 and `cheatsheets/context-and-memory.html`.
  Covered is not learned: no evidence on O3 yet.
- Seen while planning, not yet graded: in quiz 0001, answers in s1 and s2 suggest confusion about who runs tools (M4), and one s1 answer suggests belief in automatic memory across sessions (M3).
  The lesson addresses both; confirm when grading.
- Objective O3: explain context and memory in an agent (context window, what is kept between steps and between sessions, retrieval and notes as memory).

## Misconception ids added with quiz 0002
- M7: a large enough context window solves memory, so putting everything in has no real downside.
- M8: only new or final input counts; history re-sent on later calls costs nothing extra.
