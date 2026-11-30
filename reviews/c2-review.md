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

**Run:** bench/runs/c2-review/20261129-235728-agent-architecture-m30-r1

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 4/5

Factual correctness remains at 0.83. No incorrect facts
were identified by the judge, but F3.4 is still missing.
The reviewer has not fixed the coverage issue from c1-skills.

#### Pedagogy

Rating: 4/5

The teaching structure is good, and the typed-answer
reinforcement questions are still present. I like how
the lesson is structured and presented.

#### Alignment with the learning goal

Rating: 3/5

The lesson teaches the core concepts well but still
leaves out important details. This was one of my main
complaints with c1-skills and has not been fixed.

#### Overall quality

Rating: 4/5

The lesson feels more complete in terms of length,
with a length ratio of 0.99. However, it still misses
important material despite the additional review.

### Quiz

#### Difficulty

Rating: 5/5

The questions are challenging, and the correct answers
are not obvious.

#### Coverage of the lesson's core

Rating: 5/5

The quiz does a much better job of covering the material
presented in the lesson.

#### Wording and possible misreadings

Rating: 5/5

Clear, concise, and easy to understand.

#### Writing quality

Rating: 4/5

Still well written, but slightly worse than c1-skills.

#### Alignment with the learning goal

Rating: 4/5

Better alignment than before, but there is still room
to improve how the questions connect the concepts.

### Feedback

#### Useful

Rating: 4/5

The feedback is useful but not quite as good as what
I received from c1-skills.

#### Explains enough

Rating: 3/5

The feedback needs more depth. I want to understand
why I was wrong, not just what I got wrong.

#### Personalized to how I like things explained

Rating: 5/5

The personalization is still excellent and works well
with how I like to learn.

### Compared with the previous step

The reviewers improved some aspects of the learning
experience but made others worse.

| Criterion | c1-skills | c2-review |
|---|---|---|
| Quiz difficulty | 5/5 | 5/5 |
| Quiz coverage | 3/5 | 5/5 |
| Quiz wording | 5/5 | 5/5 |
| Quiz writing | 5/5 | 4/5 |
| Quiz alignment | 3/5 | 4/5 |
| Feedback usefulness | 5/5 | 4/5 |
| Feedback explanations | 4/5 | 3/5 |
| Feedback personalization | 5/5 | 5/5 |

The biggest improvement was quiz coverage. The biggest
regression was the quality of feedback explanations.

The lesson is closer to its requested length, but factual
correctness remains at 0.83. Tutor behavior compliance
also dropped from 0.67 to 0.50.

**Full run comparison:**

| Metric | c1-skills | c2-review |
|---|---|---|
| Total tokens | 2.42M | 4.04M |
| Teach tokens | 924k | 2.27M |
| Teach runtime (min) | 4.1 | 9.9 |
| Facts correct | 0.83 | 0.83 |
| Length ratio | 0.81 | 0.99 |

Total token consumption increased by approximately 67%.
I do not think the improvements from this run justify
that much additional cost, especially considering that
lesson completeness has not improved.

**After this run, in Round 2 testing:**

I wanted to reduce the cost by having the tutor write
the lesson once and make smaller, targeted edits.

| Teach metric | Original review | Optimized review |
|---|---|---|
| Total tokens | 2.27M | 1.06M |
| Output tokens | 111k | 53k |
| Runtime (min) | 9.9 | 5.0 |
| Facts correct | 0.83 | 0.83 |
| Length ratio | 0.99 | 0.85 |

This reduced teach token consumption by approximately 53%.
The optimized teach loop now uses only about 15% more
tokens than c1-skills.

This is much closer to the computational cost I was
looking for. However, this was only one teach-only test,
so I cannot yet say whether the same improvements will
carry over to a full run.

F3.4 is also still missing.

### What the next step should fix

- Preserve the cost reduction from Round 2 testing.
- Improve factual coverage and lesson completeness.
- Improve the depth and usefulness of feedback.
- Preserve quiz difficulty, coverage, and personalization.
- Improve tutor behavior without over-explaining.
- Validate the optimized architecture with a full run.

The tutor instructions should not copy benchmark probe
wording. Improvements need to apply to general learning
situations rather than specific test cases.

The recurring missing fact should also be addressed
through general teaching criteria. When explaining a
technical limitation, the lesson should explain its
effects on cost, speed, and quality.

I want the next step to focus on getting more value out
of the existing computational budget rather than simply
adding more reviewers.
