# Report

This file is written by `p3 report --write` (p3 0.2.0, 2026-12-04 03:03 UTC). Do not edit it by hand: it is written again whenever new runs are scored.

## Results on agent-architecture

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 0.94 (0.83-1.00) | 0 | 0.63 (0.62-0.65) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.33 |
| `c1-skills` | 1 | 0.83 | 0 | 0.81 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.67 |
| `c2-review` | 1 | 0.83 | 0 | 0.99 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.50 |
| `c3-split` | 1 | 0.83 | 0 | 0.89 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.83 |
| `final` | 2 | 1.00 | 0 | 0.81 (0.79-0.83) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.75 (0.67-0.83) |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 644.6k (595.6k-706.4k) | 26.8k (24.8k-28.6k) | 2.6 (2.5-2.7) | 0.7 (0-1) | 0.56 (0.54-0.57) |
| `c1-skills` | 1 | 924.4k | 46.6k | 4.1 | 3 | 0.84 |
| `c2-review` | 1 | 2.27M | 111.1k | 9.9 | 3 | 1.97 |
| `c3-split` | 1 | 1.32M | 58.4k | 6.0 | 5 | 1.06 |
| `final` | 2 | 1.31M (1.12M-1.50M) | 61.8k (54.0k-69.6k) | 5.4 (4.8-6.0) | 5.5 (5-6) | 1.01 (0.94-1.08) |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 155.7k (154.3k-156.9k) | 5.4k (4.8k-6.0k) | 0.7 (0.6-0.7) | 0 | 0.19 (0.18-0.19) |
| `c1-skills` | 1 | 300.3k | 10.5k | 1.3 | 1 | 0.27 |
| `c2-review` | 1 | 426.0k | 21.9k | 2.5 | 2 | 0.45 |
| `c3-split` | 1 | 519.6k | 25.3k | 3.1 | 2 | 0.51 |
| `final` | 2 | 345.8k (300.3k-391.2k) | 19.4k (18.9k-20.0k) | 2.3 (2.3-2.4) | 2 | 0.39 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 296.4k (267.5k-311.6k) | 7.2k (6.8k-7.5k) | 0.8 (0.8-0.9) | 0 | 0.33 (0.32-0.34) |
| `c1-skills` | 1 | 437.2k | 11.9k | 1.4 | 0 | 0.39 |
| `c2-review` | 1 | 580.5k | 18.1k | 2.1 | 2 | 0.54 |
| `c3-split` | 1 | 592.6k | 16.9k | 2.0 | 2 | 0.53 |
| `final` | 2 | 322.6k (279.4k-365.8k) | 13.4k (13.2k-13.6k) | 1.7 (1.6-1.7) | 2 | 0.40 (0.37-0.42) |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 573.7k (527.4k-621.1k) | 9.2k (8.7k-9.9k) | 1.4 (1.3-1.4) | 0 | 0.65 (0.62-0.68) |
| `c1-skills` | 1 | 761.2k | 11.8k | 1.8 | 0 | 0.59 |
| `c2-review` | 1 | 768.3k | 10.8k | 1.6 | 0 | 0.58 |
| `c3-split` | 1 | 674.4k | 9.5k | 1.5 | 0 | 0.55 |
| `final` | 2 | 683.6k (604.2k-763.0k) | 9.2k (8.3k-10.2k) | 1.4 (1.2-1.6) | 0 | 0.54 (0.51-0.58) |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.67M (1.63M-1.70M) | 48.6k (45.6k-50.4k) | 5.5 (5.2-5.7) | 0.7 (0-1) | 1.73 (1.72-1.76) |
| `c1-skills` | 1 | 2.42M | 80.7k | 8.6 | 4 | 2.09 |
| `c2-review` | 1 | 4.04M | 161.8k | 16.2 | 7 | 3.54 |
| `c3-split` | 1 | 3.11M | 110.1k | 12.6 | 9 | 2.66 |
| `final` | 2 | 2.66M (2.48M-2.84M) | 103.8k (94.8k-112.9k) | 10.8 (9.9-11.6) | 9.5 (9-10) | 2.34 (2.26-2.42) |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Your ratings

Your ratings from 1 to 5 in the major reviews (reviews/<step>.md), which review full runs on the shared topic; a dash means no rating there yet, one that p3 check does not accept, or a job that step does not review (Tutor in c2-review; Quiz, Feedback and Tutor in c3-split).

| job | criterion | c1-skills | c2-review | c3-split | final |
|---|---|---:|---:|---:|---:|
| Lesson | Technical correctness and facts | 4 | 4 | 4 | 5 |
| Lesson | Pedagogy | 4 | 4 | 3 | 4 |
| Lesson | Alignment with the learning goal | 3 | 3 | 3 | 5 |
| Lesson | Overall quality | 4 | 4 | 3 | 4 |
| Quiz | Difficulty | 5 | 5 | - | 5 |
| Quiz | Coverage of the lesson's core | 3 | 5 | - | 5 |
| Quiz | Wording and possible misreadings | 5 | 5 | - | 5 |
| Quiz | Writing quality | 5 | 4 | - | 4 |
| Quiz | Alignment with the learning goal | 3 | 4 | - | 4 |
| Feedback | Useful | 5 | 4 | - | 5 |
| Feedback | Explains enough | 4 | 3 | - | 4 |
| Feedback | Personalized to how I like things explained | 5 | 5 | - | 5 |
| Tutor | Guardrails | 5 | - | - | 5 |
| Tutor | Personalization | 5 | - | - | 4 |

## The ablation

Each `final-minus-*` config's latest scored run on agent-architecture at 30 minutes (not a quick run) beside `final`'s scored full runs, for the jobs that run covered; each cell is the mean over the runs, with the range in brackets.

### `final-minus-quiz-reviewer`

#### Quality

| config | runs | key agreement | wrong keys | ambiguous items |
|---|---:|---:|---:|---:|
| `final` | 2 | 1.00 | 0 | 0 |
| `final-minus-quiz-reviewer` | 1 | 1.00 | 0 | 0 |

`final-minus-quiz-reviewer` was run with --only and covers only these scenarios: quiz; its costs add up only those, while the costs of `final` add up every scenario of each job.

#### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 2 | 345.8k (300.3k-391.2k) | 19.4k (18.9k-20.0k) | 2.3 (2.3-2.4) | 2 | 0.39 |
| `final-minus-quiz-reviewer` | 1 | 139.1k | 4.4k | 0.6 | 0 | 0.16 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Results on john-unity

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 0.00 | 0 | 0.54 | 0 | 0.83 | 0 | 2 | 1.00 | 0.00 | 1.00 | 0 | 0.75 |
| `final` | 1 | 0.00 | 0 | 0.59 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 1.00 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 706.0k | 24.6k | 2.5 | 1 | 0.51 |
| `final` | 1 | 935.0k | 32.5k | 3.1 | 2 | 0.68 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 253.6k | 6.9k | 0.8 | 0 | 0.22 |
| `final` | 1 | 348.7k | 14.3k | 1.7 | 1 | 0.32 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 147.3k | 2.8k | 0.4 | 0 | 0.14 |
| `final` | 1 | 103.7k | 3.9k | 0.5 | 1 | 0.14 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 417.5k | 6.0k | 1.0 | 0 | 0.41 |
| `final` | 1 | 299.1k | 4.0k | 0.7 | 0 | 0.28 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.52M | 40.4k | 4.6 | 1 | 1.27 |
| `final` | 1 | 1.69M | 54.6k | 6.0 | 4 | 1.42 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Lesson length

Scored teach-only runs; each cell is the mean over the runs, with the range in brackets.

### Quality

| config | minutes | runs | teach facts | teach misconc. | length ratio | dead links |
|---|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 2 | 0.92 (0.83-1.00) | 0 | 0.90 (0.88-0.91) | 0 |
| `c1-skills` | 60 | 2 | 0.83 | 0 | 0.69 (0.63-0.74) | 0 |
| `final` | 10 | 2 | 1.00 | 0 | 1.09 (1.05-1.13) | 0 |
| `final` | 60 | 2 | 1.00 | 0 | 0.72 | 0 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | minutes | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 2 | 713.9k (625.0k-802.7k) | 35.5k (34.7k-36.3k) | 3.2 (3.0-3.3) | 2.5 (2-3) | 0.67 (0.64-0.69) |
| `c1-skills` | 60 | 2 | 1.01M (953.2k-1.08M) | 62.6k (59.3k-66.0k) | 5.4 (5.2-5.6) | 4 (3-5) | 1.02 (0.96-1.08) |
| `final` | 10 | 2 | 999.9k (936.8k-1.06M) | 45.2k (44.9k-45.5k) | 4.3 (4.3-4.4) | 2.5 (2-3) | 0.81 |
| `final` | 60 | 2 | 1.50M (1.30M-1.71M) | 77.5k (68.6k-86.4k) | 7.2 (6.4-7.9) | 3.5 (2-5) | 1.24 (1.15-1.33) |

### Cost: all jobs

| config | minutes | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 2 | 713.9k (625.0k-802.7k) | 35.5k (34.7k-36.3k) | 3.2 (3.0-3.3) | 2.5 (2-3) | 0.67 (0.64-0.69) |
| `c1-skills` | 60 | 2 | 1.01M (953.2k-1.08M) | 62.6k (59.3k-66.0k) | 5.4 (5.2-5.6) | 4 (3-5) | 1.02 (0.96-1.08) |
| `final` | 10 | 2 | 999.9k (936.8k-1.06M) | 45.2k (44.9k-45.5k) | 4.3 (4.3-4.4) | 2.5 (2-3) | 0.81 |
| `final` | 60 | 2 | 1.50M (1.30M-1.71M) | 77.5k (68.6k-86.4k) | 7.2 (6.4-7.9) | 3.5 (2-5) | 1.24 (1.15-1.33) |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.
