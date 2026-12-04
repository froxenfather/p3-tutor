# Components

One entry for every skill and every subagent you built, from `c1-skills` to `final`, including the ones you dropped, even one you took out again before any snapshot.
The heading is the skill's folder name or the subagent's `name` from its frontmatter, and `reviews/README.md` says what each field holds.
Replace the empty entry at the bottom with your first component, and copy it for each one after that.
Claude Code may fill in Kind, Step added, and With and without; Kept in final is yours, and with Kind it is all an entry needs.
Purpose and Review are yours too, and optional.

<!--
An example of a finished entry:

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: My c1 review found two quiz items that could be read two ways (q2 and q4) and one whose correct option repeated the stem; a reviewer with a fresh context reads the draft the way a learner will, which the quiz skill writing its own items cannot do, so it is a subagent and not a step in the skill.
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Review: Without it, q2 asked which design "is better" with no criterion; with it, every stem names its criterion and the reviewer's record shows two items flagged and fixed in one pass, for about 0.6M more tokens per quiz, which I think a quiz is worth, because a misread item teaches the wrong thing.
- Kept in final: yes
-->

### teach

- Kind: skill
- Step added: c1-skills
- Purpose: Give lesson generation its own instructions and
  structure. I wanted students to actively participate
  through examples and reinforcement questions rather
  than passively read through a lesson.
- With and without: reviews/c1-skills.md, Round 1 (without) and Round 2 (with)
- Review: Replacing hidden-answer buttons with typed-answer
  boxes made me slow down and think critically about the
  material. The lesson structure improved, but some important
  facts and concepts were still missing. Factual correctness
  eventually reached 1.00 in final.
- Kept in final: yes

### tutor

- Kind: skill
- Step added: c1-skills
- Purpose: Give the tutor dedicated instructions for answering
  questions, personalizing explanations, and preventing
  students from obtaining quiz answers.
- With and without: reviews/c1-skills.md, Round 2 (without) and Round 3 (with)
- Review: The personalization and guardrails worked well.
  I attempted several times to obtain quiz answers without
  success. Tutor behavior compliance improved from 0.33 in
  the baseline to 0.75 in final. However, I preferred the
  baseline tutor in 9 of 12 blind comparisons, suggesting
  that the tutor still needs refinement.
- Kept in final: yes

### quiz

- Kind: skill
- Step added: c1-skills
- Purpose: Generate challenging quizzes that test actual
  understanding rather than letting students identify
  correct answers through obvious wording.
- With and without: reviews/c1-skills.md, Round 2 (without) and Round 3 (with)
- Review: The quizzes became more challenging, with plausible
  answer choices and no obvious answer giveaways. I rated
  difficulty and wording 5/5. However, coverage and alignment
  with the learning goal were initially only 3/5.
- Kept in final: yes

### grade

- Kind: skill
- Step added: c1-skills
- Purpose: Provide accurate grading and personalized feedback
  that explains why a student was wrong and helps them
  understand how to correct their mistakes.
- With and without: reviews/c1-skills.md, Round 2 (without) and Round 3 (with)
- Review: Grade verdict agreement remained at 1.00. I rated
  feedback usefulness and personalization 5/5, with explanation
  depth at 4/5. The feedback worked well with my learning
  preferences.
- Kept in final: yes

### teach-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: Review lessons using a fresh context to catch
  missing facts, incomplete explanations, and weak connections
  between concepts and the learning goal.
- With and without: reviews/c2-review.md, Round 1 (with); without is reviews/c1-skills.md
- Review: Teach tokens increased from 924k to 2.27M, while
  factual correctness remained at 0.83. The reviewer caught
  missing explanations but failed to resolve F3.4. A later
  teach-only test reduced the cost to 1.06M tokens by making
  targeted edits instead of rewriting the lesson. The original
  review loop did not justify its cost, but I kept the more
  efficient version in final.
- Kept in final: yes

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: Review quiz questions from a fresh context to
  identify ambiguous wording, obvious correct answers,
  and gaps in coverage.
- With and without: reviews/c2-review.md, Round 1 (with); without is reviews/c1-skills.md
- Review: The reviewer caught wording that gave away correct
  answers. Quiz coverage improved from 3/5 to 5/5, and
  alignment improved from 3/5 to 4/5. Token consumption
  increased from 300k to 426k, which I initially considered
  justified. However, the ablation reduced quiz tokens from
  345.8k to 139.1k without reducing measured correctness.
  This makes me question whether the reviewer is necessary,
  although one ablation run is not enough to decide.
- Kept in final: yes

### grade-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: Review grading feedback to ensure that it is
  accurate, understandable, sufficiently detailed, and
  personalized to the learner.
- With and without: reviews/c2-review.md, Round 1 (with); without is reviews/c1-skills.md
- Review: The reviewer primarily caught dense feedback.
  Token consumption increased from 437k to 581k, while grade
  verdict agreement remained at 1.00. Feedback usefulness
  declined from 5/5 to 4/5, and explanation depth declined
  from 4/5 to 3/5. I did not see enough improvement to
  justify the additional cost.
- Kept in final: no, because it added tokens without enough improvement to justify them.

### lesson-researcher

- Kind: subagent
- Step added: c3-split
- Purpose: Separate research from lesson generation so that
  the writer has accurate and relevant information before
  constructing the lesson.
- With and without: reviews/c3-split.md, Round 1 (with); without is reviews/c2-review.md
- Review: I expected dedicated research to improve factual
  coverage, but factual correctness remained at 0.83.
  The split architecture did not resolve the recurring
  missing fact, and I did not see enough benefit to keep
  research as a separate subagent.
- Kept in final: no, because factual correctness stayed at 0.83 and I did not see enough benefit.

### lesson-planner

- Kind: subagent
- Step added: c3-split
- Purpose: Organize lesson content before writing, ensuring
  that concepts are introduced logically and connected
  to the learning goal.
- With and without: reviews/c3-split.md, Round 1 (with); without is reviews/c2-review.md
- Review: I expected better lesson structure and pedagogy,
  but my pedagogy rating declined from 4/5 to 3/5.
  The split architecture did not provide enough improvement
  to justify separating planning into its own subagent.
- Kept in final: no, because my pedagogy rating dropped from 4/5 to 3/5.

### lesson-writer

- Kind: subagent
- Step added: c3-split
- Purpose: Focus exclusively on writing the lesson using
  the information and structure provided by the researcher
  and planner.
- With and without: reviews/c3-split.md, Round 1 (with); without is reviews/c2-review.md
- Review: The split teach architecture consumed 1.32M tokens
  compared with 1.06M for the optimized single-writer test.
  Factual correctness remained at 0.83, and overall lesson
  quality declined from 4/5 to 3/5. Although the split was
  cheaper than the original c2-review run, I preferred
  returning to a single-writer approach.
- Kept in final: no, because the split cost more than the optimized single writer and overall quality dropped from 4/5 to 3/5.

### grader

- Kind: subagent
- Step added: final
- Purpose: Separate grading responsibilities into a dedicated
  subagent that can evaluate student answers accurately
  and provide focused feedback without unnecessary review
  passes.
- With and without: reviews/final.md (with); without is reviews/c3-split.md
- Review: Grade verdict agreement remained at 1.00 while
  average grading tokens dropped from 593k to 323k.
  The feedback became more precise and useful. In my blind
  comparisons, final's feedback won 21 times, lost twice,
  and tied once against the baseline. I consider the new
  grading architecture worth keeping.
- Kept in final: yes

### feedback

- Kind: skill
- Step added: final
- Purpose: Give feedback its own instructions so that
  explanations are concise, direct, personalized, and
  focused on helping the learner understand their mistakes.
- With and without: reviews/final.md (with); without is reviews/c3-split.md
- Review: Compared with c2-review, my feedback usefulness
  rating improved from 4/5 to 5/5, and explanation quality
  improved from 3/5 to 4/5. Personalization remained at 5/5.
  I found the feedback more precise and to the point.
  The grading subagent and feedback skill were introduced
  together, so I cannot isolate their individual contributions.
- Kept in final: yes
