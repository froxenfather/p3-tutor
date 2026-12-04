# Reviews: final

## Major review

**Run:** bench/runs/final/20261201-014307-agent-architecture-m30-r2

**Live tries:**

See Session 1 under Learning sessions.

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
c2-review.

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
this an improvement over c2-review.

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
well with how I like to learn. However, compared with
c1-skills, the tutor occasionally adds unnecessary
information and noise.

### Compared with the previous step

The following numbers compare the c3-split full run
with the average of the two final full runs.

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

Final reduced total token consumption by approximately
14% compared with c3-split while finally achieving
complete factual coverage.

I am particularly happy that F3.4 is no longer missing.
Splitting the teach job never fixed this issue, while
returning to a single writer with better instructions
appears to have addressed it.

Compared with c2-review, the quiz maintained its quality
while becoming slightly longer and harder. Feedback
usefulness improved from 4/5 to 5/5, and explanation
quality improved from 3/5 to 4/5.

The new grading architecture is also much more efficient.
Grade tokens decreased from 593k in c3-split to 323k
in final, while the feedback became more precise.

Compared with c1-skills, tutor behavior improved from
0.67 to 0.75, although my personalization rating
declined from 5/5 to 4/5.

**Blind comparisons against the baseline:**

| Job | Baseline wins | Final wins | Ties |
|---|---|---|---|
| Teach | 0 | 2 | 0 |
| Quiz | 2 | 0 | 0 |
| Grade | 2 | 21 | 1 |
| Tutor | 9 | 3 | 0 |

The blind comparisons made me reconsider some of my
earlier opinions. Teaching and grading performed well,
but I preferred the baseline quiz and tutor.

The teaching comparison was not effectively blinded,
since I could identify both configurations. Grading
provided the strongest evidence of improvement.

Final remains approximately 1.6 times as expensive
as the baseline. I believe the improvements in teaching
and grading are valuable, but the blind comparisons
and quiz reviewer ablation make me question whether
every component justifies its cost.

These comparisons remain preliminary because most
configurations only have one full run, and several
architectural changes were made together.

### What I would do next

- Reduce lesson density without sacrificing factual coverage.
- Improve lesson length accuracy.
- Reduce unnecessary noise in tutor responses.
- Investigate the recurring p03 tutor failure.
- Preserve the efficiency of the new grading architecture.
- Investigate whether the quiz reviewer is worth its cost.
- Improve quiz and tutor quality based on the blind comparisons.
- Test the architecture across additional learning topics.
- Conduct more runs to better understand performance variability.

My biggest takeaway is that more agents do not necessarily
make a better tutor. Giving agents clear instructions
and specific responsibilities appears to provide more
value than adding unnecessary architectural complexity.

Moving forward, I would focus on refining the existing
architecture rather than expanding it further.

## Learning sessions

### Session 1

**Date:** 12/3/2026

**Topic:** john-unity

I learned a lot more about my own topics and most importatnly hotkeys that I did not know of before. The tutor was excellent and most importantly did not leak anything bad. Finally, I reinforced my already knowledge with new ideas on hwo to use ProBuilder!!

### Session 2

**Date:** TODO

**Topic:** TODO

TODO

### Session 3

**Date:** TODO

**Topic:** TODO

TODO

## Test topics

### john-unity

The test topic focuses on learning ProBuilder in Unity,
particularly editing and manipulating geometry.

| Metric | c0-baseline | final |
|---|---|---|
| Facts correct | 0.00 | 0.00 |
| Length ratio | 0.54 | 0.59 |
| Quiz key agreement | 0.83 | 1.00 |
| Ambiguous quiz items | 2 | 0 |
| Tutor behavior met | 0.75 | 1.00 |
| Grade verdict agreement | 1.00 | 1.00 |
| Total tokens | 1.52M | 1.69M |

Final improved quiz accuracy and eliminated both ambiguous
quiz items. Tutor behavior also improved from 0.75 to 1.00,
while total token consumption increased by only about 11%.

However, neither configuration correctly covered the
required teaching facts according to the judge, and both
lessons fell below the acceptable length range.

Based on these measurements, I would lean toward final
because of its more reliable quiz and tutor performance.
However, the factual coverage results prevent me from
confidently saying it produces a better lesson.

The improvements in quiz and tutor performance generalized
to the test topic, but the improvements in factual coverage
that I observed on the shared topic did not.

I would investigate why both configurations scored 0.00
on teaching facts before making further architectural
changes.
