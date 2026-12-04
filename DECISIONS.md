# Decision log

The decisions you made on the ladder, in your own words.
About one to two pages in total: each answer is two to four sentences with one number or one quote in it.

This file is the write-up of the project since version 0.2.
It replaces `EVAL.md`, which you no longer need to write.
If you already wrote a section of `EVAL.md` that answers a prompt here, keep it and point to it, such as "See EVAL.md, section 3", with one sentence that gives the answer.

The numbers come from `REPORT.md`, which `uv run p3 report --write` writes from your scored runs, so you never copy a table by hand.
Your ratings come from your major reviews in `reviews/`.
Specifics beat polish: a short, honest answer with a number in it is worth more than a long vague one, and "it did not pay off" is a full answer when you measured it.

Answer prompts 1 to 3 as you finish each step, while the decision is still fresh, and the rest once `final` has its runs.
Each prompt ends with a marker line.
Replace that line with your answer.
`uv run p3 check` reports a marker as work still to do, and `uv run p3 check --final` fails while any marker is left.

Please do not let an agent write these for you.
They are about what you chose and what you saw, and the Builder and the Guide never write them.

---

## 1. Step 1: the skill change that mattered most

Of everything you changed while building `c1-skills`, which one change to a skill made the biggest difference, and how do you know?
Name the round, and give the evidence: a rating that moved, a check in `REPORT.md` that moved, or a quote from an output before and after.

In Round 1, I removed the show-answer buttons from multiple-choice questions and made free-response questions require user input before revealing the answer. This encourages students to actively recall and apply what they have learned rather than simply revealing the answer, thinking "Okay, this makes sense," and moving on. When I tested this change myself, I found that I slowed down, thought more critically about the material, and made a genuine effort to answer each question. Although I did not formally measure retention, my experience suggests that requiring active participation creates a more engaging and effective learning experience. The baseline lesson had 8 answer buttons, and the c1-skills lesson has 0 buttons and 6 typed-answer boxes.

---

## 2. Step 2: which review loop earned its cost

In `c2-review` you put reviewers on teach, quiz and grade.
Which loop earned its cost and which did not?
For each of the two, give what it cost in tokens against `c1-skills` and one thing its reviewer caught, or say that it caught nothing.

The quiz review loop earned its additional cost, while the teach review loop did not. The quiz loop increased token consumption from 300k to 426k, but the reviewer caught wording that gave away correct answers, and my quiz coverage rating improved from 3/5 to 5/5. The teach loop increased token consumption from 924k to 2.27M without improving factual correctness. Although the reviewer identified missing explanations, F3.4 remained unresolved. After optimizing the teach loop to write the lesson once and make targeted edits, its cost dropped to 1.06M tokens in a separate teach-only test. Overall, the full run increased token consumption by approximately 67%, from 2.42M to 4.04M. I believe the quiz review justified its additional cost, while the teach review still needs to demonstrate meaningful quality improvements.
---

## 3. Step 3: whether splitting the teach job paid

`c3-split` splits the teach job across subagents.
Did the lesson get better by your own ratings, and what did the split cost against `c2-review`?
Say in one sentence whether you would pay that price again.

Hell no. Pedagogy and overall lesson quality both dropped from 4/5 to 3/5, factual correctness remained at 0.83, and we had still not resolved F3.4. Although total token consumption decreased from 4.04M to 3.11M compared with `c2-review`, the split teach job cost 1.32M tokens compared with the optimized single-writer approach's 1.06M. I would not pay that additional cost again for a more complicated architecture that produced a worse learning experience.

---


## 4. `final`: what you kept, what you dropped, and a change that did not pay

I kept the dedicated skills, the single-writer teaching
approach, and the quiz reviewer. I moved toward a dedicated
grader with a feedback skill and dropped the split teaching
architecture because I wanted components to justify their
cost through measurable improvements.

Splitting the teach job was my biggest unsuccessful change.
I expected specialized agents to improve lesson completeness,
but factual correctness stayed at 0.83 and my overall
lesson rating dropped from 4/5 to 3/5. Returning to a single
writer with better instructions brought factual correctness
to 1.00 while reducing overall token consumption.

---

## 5. The ablation

I removed the quiz reviewer to see whether its additional
cost was actually necessary. I expected token consumption
to decrease substantially, with a potential decline in
quiz quality or an increase in ambiguous questions.

Without the reviewer, quiz tokens dropped from an average
of 345.8k to 139.1k, a reduction of approximately 60%.
Key agreement remained at 1.00, with no wrong keys or
ambiguous items.

This makes me question whether the reviewer is worth its
cost. However, one run cannot establish that the reviewer
is unnecessary, particularly because the automated scores
do not capture every aspect of quiz quality.

---


## 6. Your blind picks against your open reviews

| Job | Baseline wins | Final wins | Ties |
|---|---|---|---|
| Teach | 0 | 2 | 0 |
| Quiz | 2 | 0 | 0 |
| Grade | 2 | 21 | 1 |
| Tutor | 9 | 3 | 0 |

The blind comparisons agreed with my open reviews for teaching
and grading but surprised me for the quiz and tutor. Despite
rating the final quiz highly, I preferred the baseline in
both blind comparisons, and I preferred the baseline tutor
in 9 of 12 comparisons.

I suspect that knowing how much work went into final may
have influenced my open reviews. The grading results are
particularly convincing, with 21 wins against 2 losses,
although the lesson comparisons were not effectively blinded
because I could identify the configurations both times.


---

## 7. The test topic

On my ProBuilder test topic, final improved quiz key
agreement from 0.83 to 1.00, eliminated two ambiguous
quiz items, and improved tutor behavior from 0.75 to 1.00.

However, factual correctness remained at 0.00 for both
configurations, meaning the teaching improvements did not
carry over successfully according to the benchmark.
Both configurations also fell below the benchmark's
acceptable lesson length.

The results were mixed. Final improved quiz and tutor
performance, but the teaching improvements I observed
on the shared topic did not generalize to my test topic.

---

## 8. The judge check

I independently evaluated ten items before looking at
the judge's verdicts and agreed with it on TODO out of 10.

One disagreement involved TODO.

This showed me that TODO.

---


## 9. The stretch

I conducted a length study to determine whether final
maintained factual correctness better than c1-skills as
lesson length increased from 10 to 60 minutes.

Final maintained factual correctness at 1.00, while
c1-skills declined from 0.92 to 0.83. The difference in
decline was approximately 0.09, below my preregistered
threshold of 0.30.

According to my decision rule, no difference as large
as delta was observed on these runs. Both configurations
also failed my length tolerance at 60 minutes, limiting
what I can conclude about scaling to longer lessons.
