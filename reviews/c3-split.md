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

**Run:** bench/runs/c3-split/20261201-001920-agent-architecture-m30-r1

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 4/5

Factual correctness remains at 0.83, with F3.4 still
missing. Splitting the teach job did not resolve the
coverage issues from the previous configurations.

#### Pedagogy

Rating: 3/5

The teaching structure remains decent, but the lesson
is dense. I do not see enough improvement in the
learning experience to justify splitting the teach job.

#### Alignment with the learning goal

Rating: 3/5

The lesson still leaves out important details despite
having additional specialized subagents. The same
coverage issues persist.

#### Overall quality

Rating: 3/5

I found the split architecture largely unnecessary.
The additional complexity does not appear to provide
a meaningful improvement in lesson quality.

### Compared with the previous step

| Metric | c2-review | c3-split |
|---|---|---|
| Total tokens | 4.04M | 3.11M |
| Teach tokens | 2.27M | 1.32M |
| Total runtime (min) | 16.2 | 12.6 |
| Facts correct | 0.83 | 0.83 |
| Length ratio | 0.99 | 0.89 |
| Tutor behavior met | 0.50 | 0.83 |
| Quiz key agreement | 1.00 | 1.00 |
| Grade verdict agreement | 1.00 | 1.00 |

Although total cost decreased by approximately 23% compared
with c2-review, this comparison does not account for the
optimized single-writer loop introduced after that run.

| Teach metric | c2 optimized | c3-split full run |
|---|---|---|
| Tokens | 1.06M | 1.32M |
| Facts correct | 0.83 | 0.83 |
| Length ratio | 0.85 | 0.89 |

Compared with the optimized single-writer approach,
splitting the teach job increased token consumption
by approximately 25% without improving factual correctness.

The two earlier c3 teach-only tests also consumed
1.53M and 1.73M tokens, showing considerable variation
between runs.

While tutor behavior improved, I cannot attribute this
improvement specifically to splitting the teach job.

Overall, I do not think splitting the teach job earned
its additional cost. The architecture became more
complicated without a meaningful improvement in the
lesson itself.

### What the next step should fix

- Reduce unnecessary subagent calls and complexity.
- Return to a more efficient lesson generation process.
- Improve factual coverage and lesson completeness.
- Preserve the improvements in tutor behavior.
- Make lessons less dense without sacrificing important
  information.
- Keep components that demonstrate meaningful improvements
  rather than adding complexity for its own sake.

For the final configuration, I want to prioritize
efficiency and actual learning quality over architectural
complexity. More agents do not necessarily make a
better tutor, and these results suggest that splitting
the teach job has not been worth the additional cost.
