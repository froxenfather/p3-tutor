# Reviews: c2-review

Your quick rounds while you build the review loops on teach, quiz and grade, and then the major review of `c2-review`.
Add one reviewer subagent per round, so the run before it shows the output without it and the run after it shows the output with it.
The major review covers the lesson, the quiz and the feedback, and its previous step is `c1-skills`.
Say in it whether the problems your `c1-skills` review found are gone.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c1-skills/20261127-193001-agent-architecture-m30-r1

**My thoughts:**
This configuration improves upon the baseline in lesson
structure, quiz quality, tutor personalization, and
guardrail effectiveness.

However, these improvements come at a substantial
computational cost. Lesson generation consumes approximately
1.4 times the baseline's tokens, while quiz generation
consumes approximately 1.9 times as many tokens.

My initial concern was factual correctness, but the judge
identified a missing fact rather than an incorrect one.
A baseline run also missed the same fact.

The primary concern moving forward is whether these
improvements can be maintained while reducing computational
cost and improving lesson completeness.

What the next step should fix

- Reduce token consumption without sacrificing teaching,
  quiz, or tutor quality.
- Ensure the lesson covers all required facts and concepts.
- Improve the connections between individual concepts
  and the broader learning goal.
- Include important explanations in the original lesson
  rather than relying on the learner to discover missing
  material through follow-up questions.
- Preserve the existing personalization, quiz difficulty,
  and tutor guardrails.


**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/teach-reviewer.md, tutor/.claude/agents/quiz-reviewer.md, tutor/.claude/agents/grade-reviewer.md, tutor/.claude/skills/teach/SKILL.md, tutor/.claude/skills/quiz/SKILL.md, tutor/.claude/skills/grade/SKILL.md
- Why: Your c1 notes asked for complete lessons that tie concepts to the goal while keeping cost down, so each job gets a reviewer with a checklist from those notes, a draft in drafts/, and a cap of one pass.

### Round 2

**Run:** bench/runs/c2-review/20261129-235728-agent-architecture-m30-r1

**My thoughts:**

Total costs almost doubled again, its clear longer lessons are noth worth the cost. Looking to cut down teaching and improve the tutor.
Lets write the lesson only ONCE and then make small edits?

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/SKILL.md, tutor/.claude/agents/teach-reviewer.md, tutor/.claude/skills/tutor/SKILL.md
- Why: Your thoughts said longer lessons are not worth the cost, so the lesson is written once and patched, and the reviewer has fewer checks, no web tools and a lower turn limit; the tutor also got length, level and invite rules.

## Major review

**Run:** bench/runs/c2-review/TODO

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: TODO

TODO

#### Pedagogy

Rating: TODO

TODO

#### Alignment with the learning goal

Rating: TODO

TODO

#### Overall quality

Rating: TODO

TODO

### Quiz

#### Difficulty

Rating: TODO

TODO

#### Coverage of the lesson's core

Rating: TODO

TODO

#### Wording and possible misreadings

Rating: TODO

TODO

#### Writing quality

Rating: TODO

TODO

#### Alignment with the learning goal

Rating: TODO

TODO

### Feedback

#### Useful

Rating: TODO

TODO

#### Explains enough

Rating: TODO

TODO

#### Personalized to how I like things explained

Rating: TODO

TODO

### Compared with the previous step

TODO

### What the next step should fix

TODO
