---
name: grade
description: Grade a learner's submission to a quiz with a verdict and feedback on every answer; use it when the learner hands in answers or asks for grading.
argument-hint: "Which quiz should I grade?"
---

# Grade

Read `PREFERENCES.md`, `NOTES.md`, `.claude/skills/teach/references/GRADING.md`, the quiz, its key and the submission, and the lesson if there is one.

1. Give every item a verdict and, where the response shows one, the misconception.
2. Write feedback for this learner, in the way `PREFERENCES.md` asks: why the answer is right or wrong, and one thing to do next. Never just "correct" or "wrong".
3. Write the draft to `drafts/grades-NNNN-sN.json` as `FORMATS.md` shows, then review it once: start the `grade-reviewer` subagent with the draft path, the quiz, its key and the submission. Fix every finding, or say why not, then write `grades/NNNN-sN.json` once (one pass only) and a short record to `review-records/NNNN-grade-sN.md`.
4. Write a learning record for what the grades show, in the format in `.claude/skills/teach/references/LEARNING-RECORD-FORMAT.md`, and update `NOTES.md`.
5. Finish with a short summary and the one next step.
