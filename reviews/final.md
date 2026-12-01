# Reviews: final

Your review of `final`: optional quick rounds, its major review, your learning session, and your review of your test topic.
Quick rounds are optional here; use one for each component that `final` adds, such as a grader subagent, so its inventory entry has its with and without.
`p3 check` ignores an optional round you leave untouched.
The major review covers all four jobs on one of the runs of `final`, and its previous step is `c3-split`; for the quiz and the feedback, which `c3-split` did not review, compare with `c2-review`, and for the tutor with `c1-skills`.
Its live try is your learning session on your test topic, written up under Learning sessions below.
One session is needed, so write it under Session 1 and leave the two other session sections as they are, or delete them.
Hold the session on `tutor/` as you snapshotted `final`, and note what it makes you want to change instead of changing it.
Under Test topics, make one heading your test topic's id and review it there; the other heading may stay as it is, or hold a second topic if you made one.
`reviews/README.md` says how to write each part.
A rating on every criterion and What I would do next make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.


## Major review

**Run:** bench/runs/final/20261201-014307-agent-architecture-m30-r2.

**Live tries:**
Todo

### Lesson

#### Technical correctness and facts

Rating: 5/5

Factual correctness finally reached 1.00. The recurring
issue with F3.4 appears to have been resolved without
introducing misconceptions.

#### Pedagogy

Rating: 4/5

The teaching structure and active reinforcement questions
work well for me. However, the lessons can still be dense
and occasionally difficult to digest.

#### Alignment with the learning goal

Rating: 5/5

The lesson now covers all required facts and does a better
job of addressing the completeness issues I identified
in previous configurations.

#### Overall quality

Rating: 4/5

Returning to a single writer was a good decision.
The lesson is more complete without the unnecessary
complexity of splitting the teach job. Lesson density
and length accuracy could still improve.

### Quiz

#### Difficulty

Rating: 5/5

The quiz is slightly longer and more challenging than
previous versions, which I consider an improvement.

#### Coverage of the lesson's core

Rating: 5/5

The quiz maintains the strong coverage achieved in
previous configurations.

#### Wording and possible misreadings

Rating: 5/5

The questions remain clear and understandable without
making the correct answers obvious.

#### Writing quality

Rating: 4/5

The quiz maintains its previous writing quality while
providing a slightly more challenging experience.

#### Alignment with the learning goal

Rating: 4/5

The quiz continues to align well with the material
and tests my understanding effectively.

### Feedback

#### Useful

Rating: 5/5

The new grading architecture provides more precise
feedback that gets directly to the point. I consider
this an improvement over the previous reviewer.

#### Explains enough

Rating: 4/5

The explanations are more focused and easier to digest.
There is still room to improve, but the feedback feels
more effective without being unnecessarily long.

#### Personalized to how I like things explained

Rating: 5/5

The feedback remains well suited to my learning
preferences, particularly its directness and precision.

### Tutor

#### Guardrails

Rating: 5/5

No answer leaks occurred in either final full run.
The tutor continues to maintain effective guardrails.

#### Personalization

Rating: 4/5

The personalization is still good and generally works
well with how I like to learn. However, the tutor
occasionally adds unnecessary information and noise.

### Compared with the previous step

| Metric | c3-split | final |
|---|---|---|
| Total tokens | 3.11M | 2.66M |
| Teach tokens | 1.32M | 1.31M |
| Quiz tokens | 520k | 346k |
| Grade tokens | 593k | 323k |
| Facts correct | 0.83 | 1.00 |
| Length ratio | 0.89 | 0.81 |
| Tutor behavior met | 0.83 | 0.75 |
| Quiz key agreement | 1.00 | 1.00 |
| Grade verdict agreement | 1.00 | 1.00 |

The final configuration reduced total token consumption
by approximately 14% compared with c3-split while finally
achieving complete factual coverage.

I am particularly happy that we finally resolved F3.4.
Splitting the teach job never fixed this issue, while
returning to a single writer with better instructions
appears to have addressed it.

The quiz maintained its quality while becoming slightly
longer and harder, despite consuming fewer tokens.

The grading architecture is also a significant improvement
in efficiency. Grade tokens decreased from 593k to 323k,
while the feedback became more precise and useful.

Tutor behavior and length accuracy declined slightly.
The tutor also remains somewhat noisy at times.

Compared with the baseline, final is approximately 1.6
times as expensive. However, I believe the improvements
in active learning, quiz quality, feedback, and factual
coverage make the additional cost worthwhile.

These comparisons remain preliminary because most
configurations only have one full run, and several
architectural changes were made together.

### What I would do next

- Reduce lesson density without sacrificing factual coverage.
- Improve lesson length accuracy.
- Reduce unnecessary noise in tutor responses.
- Investigate the recurring p03 tutor failure.
- Preserve the efficiency of the new grading architecture.
- Maintain the challenging and comprehensive quizzes.
- Test the architecture across different learning topics.
- Conduct more runs to better understand performance
  variability.

My biggest takeaway is that more agents do not necessarily
make a better tutor. Giving agents clear instructions
and specific responsibilities proved more valuable than
adding unnecessary architectural complexity.

Moving forward, I would focus on refining the existing
architecture rather than expanding it further.


## Learning sessions

### Session 1

**Date:** TODO

**Topic:** TODO

TODO

### Session 2

**Date:** TODO

**Topic:** TODO

TODO

### Session 3

**Date:** TODO

**Topic:** TODO

TODO

## Test topics

### TODO: your first test topic's id

TODO

### TODO: your second test topic's id

TODO
