# Reviews: c3-split

Your quick rounds while you split up the teach job, and then the major review of `c3-split`.
Add one subagent of the teach pipeline per round, so the run before it shows the lesson without it and the run after it shows the lesson with it.
The major review covers the lesson only, and its previous step is `c2-review`.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c2-review/20261129-235728-agent-architecture-m30-r1

**My thoughts:**
The reviewers improved quiz coverage and alignment with the
learning goal, but feedback quality declined and factual
completeness remained unchanged at 0.83. Total token consumption
increased by 67%, which I do not think was justified by the
improvements.

After optimizing the teach loop to write the lesson once and
make targeted edits, teach tokens dropped from 2.27M to 1.06M
without sacrificing factual correctness. This is only about
15% more than c1-skills, which is a much more reasonable cost.
However, this was only tested in a single teach-only run.

Moving forward, I want to preserve these cost reductions while
improving lesson completeness, feedback depth, and tutor
behavior. Rather than adding more reviewers, I want to get
more value out of the existing architecture. Any changes
should generalize across learning topics rather than target
specific benchmark failures.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-researcher.md, tutor/.claude/agents/lesson-planner.md, tutor/.claude/agents/lesson-writer.md, tutor/.claude/skills/teach/SKILL.md
- Why: Your c2 notes asked for more complete lessons at the same efficiency, so the teach job is split into research, planning and writing with short handoffs.

### Round 2

**Run:** bench/runs/_live/20261130-034351-agent-architecture-m30-r1

**My thoughts:**

Pissed the facts correct is stuck at .83. The new token cost is basically useless as well with the length ratio being the only okay thing here. And still missing F3.4.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/agents/lesson-researcher.md, tutor/.claude/agents/lesson-planner.md, tutor/.claude/agents/lesson-writer.md, tutor/.claude/skills/teach/SKILL.md, tutor/.claude/skills/tutor/SKILL.md
- Why: Your thoughts said the added token cost bought little beyond length, so handoffs are shorter, the researcher and writer read less, and the teach skill no longer rereads the lesson.

## Major review

**Run:** bench/runs/c3-split/TODO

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

### Compared with the previous step

TODO

### What the next step should fix

TODO
