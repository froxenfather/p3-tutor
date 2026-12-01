---
name: grade
description: Grade a learner's submission to a quiz with a verdict and feedback on every answer; use it when the learner hands in answers or asks for grading.
argument-hint: "Which quiz should I grade?"
---

# Grade

1. Work out which quiz and submission are meant from `quizzes/` and `submissions/`. If the learner gave answers in the chat, write them as a submission, as `FORMATS.md` shows.
2. Start the `grader` subagent with the quiz and submission ids. It grades and writes every file. Do not read `keys/` yourself.
3. Finish with its short summary and the one next step.
