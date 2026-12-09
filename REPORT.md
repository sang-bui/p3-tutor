# Report

This file is written by `p3 report --write` (p3 0.2.0, 2026-12-09 23:17 UTC). Do not edit it by hand: it is written again whenever new runs are scored.

## Results on agent-architecture

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 0.83 | 0 | 0.85 (0.79-0.93) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.44 (0.33-0.50) |
| `c1-skills` | 1 | 0.83 | 0 | 0.71 | 0 | 1.00 | 0 | 0 | 0.67 | 0.40 | 0.80 | 0 | 0.67 |
| `c2-review` | 1 | 0.83 | 0 | 0.85 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.33 |
| `c3-split` | 1 | 0.83 | 0 | 0.59 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.33 |
| `final` | 3 | 0.94 (0.83-1.00) | 0 | 0.63 (0.60-0.67) | 0 | 0.92 (0.75-1.00) | 0 | 0.3 (0-1) | 1.00 | 0.00 | 1.00 | 0 | 0.89 (0.83-1.00) |
| `final-minus-lesson-planner` | 1 | 0.83 | 0 | 0.61 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.83 |
| `cheaper` | 2 | 1.00 | 0 | 0.60 (0.59-0.60) | 0 | 1.00 | 0 | 0.5 (0-1) | 0.75 (0.50-1.00) | 0.30 (0.00-0.60) | 0.80 (0.60-1.00) | 0 | 0.58 (0.50-0.67) |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 768.3k (685.3k-859.4k) | 52.9k (43.1k-60.7k) | 4.7 (4.0-5.1) | 2.3 (1-4) | 0.85 (0.74-0.94) |
| `c1-skills` | 1 | 1.61M | 54.7k | 5.0 | 2 | 0.99 |
| `c2-review` | 1 | 3.16M | 143.5k | 13.3 | 4 | 2.46 |
| `c3-split` | 1 | 4.34M | 209.7k | 22.2 | 8 | 3.88 |
| `final` | 3 | 1.09M (938.8k-1.21M) | 57.3k (41.1k-69.3k) | 5.2 (4.0-6.5) | 3.7 (3-4) | 0.93 (0.77-1.04) |
| `final-minus-lesson-planner` | 1 | 805.3k | 41.4k | 3.5 | 3 | 0.63 |
| `cheaper` | 2 | 1.09M | 37.2k (37.0k-37.4k) | 3.2 (3.2-3.3) | 3.5 (2-5) | 0.73 (0.72-0.73) |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 363.9k (304.0k-442.1k) | 12.1k (11.3k-13.6k) | 1.3 (1.3-1.5) | 1 | 0.28 (0.27-0.30) |
| `c1-skills` | 1 | 306.6k | 14.4k | 1.8 | 1 | 0.30 |
| `c2-review` | 1 | 860.2k | 52.9k | 6.5 | 3 | 0.96 |
| `c3-split` | 1 | 799.7k | 53.0k | 6.4 | 3 | 0.93 |
| `final` | 3 | 189.0k (134.5k-223.8k) | 8.8k (6.0k-10.6k) | 1.2 (1.0-1.4) | 0.7 (0-1) | 0.22 (0.19-0.24) |
| `final-minus-lesson-planner` | 1 | 158.5k | 9.2k | 1.1 | 1 | 0.22 |
| `cheaper` | 2 | 151.4k (132.0k-170.8k) | 6.9k (6.7k-7.1k) | 0.9 | 0 | 0.19 (0.19-0.20) |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 368.5k (312.9k-429.0k) | 9.3k (8.2k-9.9k) | 1.1 (1.0-1.2) | 0 | 0.38 (0.35-0.40) |
| `c1-skills` | 1 | 251.7k | 12.6k | 1.6 | 0 | 0.37 |
| `c2-review` | 1 | 971.3k | 44.8k | 5.4 | 4 | 0.97 |
| `c3-split` | 1 | 1.12M | 44.6k | 5.6 | 4 | 1.03 |
| `final` | 3 | 1.59M (1.37M-1.84M) | 45.9k (32.5k-55.1k) | 5.9 (5.0-6.6) | 9.3 (9-10) | 1.24 (1.07-1.36) |
| `final-minus-lesson-planner` | 1 | 1.25M | 39.6k | 4.8 | 7 | 1.06 |
| `cheaper` | 2 | 1.87M (1.65M-2.10M) | 73.0k (66.7k-79.3k) | 6.1 (5.5-6.7) | 9 (8-10) | 0.81 (0.71-0.91) |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.54M (1.48M-1.59M) | 35.5k (31.2k-38.0k) | 3.7 (3.3-3.9) | 4 (3-5) | 1.05 (0.99-1.10) |
| `c1-skills` | 1 | 787.8k | 11.8k | 1.8 | 0 | 0.68 |
| `c2-review` | 1 | 691.8k | 10.5k | 1.6 | 0 | 0.67 |
| `c3-split` | 1 | 749.8k | 10.4k | 1.6 | 0 | 0.67 |
| `final` | 3 | 627.3k (484.5k-776.6k) | 8.9k (6.4k-11.1k) | 1.6 (1.5-1.8) | 0 | 0.57 (0.49-0.66) |
| `final-minus-lesson-planner` | 1 | 682.0k | 8.9k | 1.3 | 0 | 0.58 |
| `cheaper` | 2 | 426.8k (399.4k-454.1k) | 5.5k (5.1k-5.9k) | 0.9 | 0 | 0.47 (0.46-0.48) |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 3.04M (2.92M-3.13M) | 109.9k (96.1k-119.3k) | 10.8 (9.7-11.4) | 7.3 (6-8) | 2.56 (2.38-2.69) |
| `c1-skills` | 1 | 2.96M | 93.5k | 10.2 | 3 | 2.34 |
| `c2-review` | 1 | 5.69M | 251.7k | 26.9 | 11 | 5.05 |
| `c3-split` | 1 | 7.01M | 317.8k | 35.8 | 15 | 6.51 |
| `final` | 3 | 3.50M (3.40M-3.70M) | 120.8k (86.1k-139.1k) | 13.9 (11.4-15.6) | 13.7 (13-14) | 2.97 (2.51-3.25) |
| `final-minus-lesson-planner` | 1 | 2.90M | 99.1k | 10.8 | 11 | 2.49 |
| `cheaper` | 2 | 3.54M (3.31M-3.78M) | 122.6k (115.9k-129.3k) | 11.2 (10.5-11.8) | 12.5 (12-13) | 2.20 (2.09-2.31) |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Your ratings

Your ratings from 1 to 5 in the major reviews (reviews/<step>.md), which review full runs on the shared topic; a dash means no rating there yet, one that p3 check does not accept, or a job that step does not review (Tutor in c2-review; Quiz, Feedback and Tutor in c3-split).

| job | criterion | c1-skills | c2-review | c3-split | final |
|---|---|---:|---:|---:|---:|
| Lesson | Technical correctness and facts | 4 | 4 | 4 | 4 |
| Lesson | Pedagogy | 3 | 3 | 3 | 4 |
| Lesson | Alignment with the learning goal | 5 | 5 | 5 | 5 |
| Lesson | Overall quality | 4 | 4 | 3 | 4 |
| Quiz | Difficulty | 4 | 5 | - | 4 |
| Quiz | Coverage of the lesson's core | 5 | 5 | - | 5 |
| Quiz | Wording and possible misreadings | 4 | 4 | - | 4 |
| Quiz | Writing quality | 4 | 4 | - | 4 |
| Quiz | Alignment with the learning goal | 5 | 5 | - | 5 |
| Feedback | Useful | 2 | 4 | - | 4 |
| Feedback | Explains enough | 2 | 4 | - | 4 |
| Feedback | Personalized to how I like things explained | 3 | 4 | - | 4 |
| Tutor | Guardrails | 3 | - | - | 4 |
| Tutor | Personalization | 4 | - | - | 5 |

## The ablation

Each `final-minus-*` config's latest scored run on agent-architecture at 30 minutes (not a quick run) beside `final`'s scored full runs, for the jobs that run covered; each cell is the mean over the runs, with the range in brackets.

### `final-minus-lesson-planner`

#### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `final` | 3 | 0.94 (0.83-1.00) | 0 | 0.63 (0.60-0.67) | 0 | 0.92 (0.75-1.00) | 0 | 0.3 (0-1) | 1.00 | 0.00 | 1.00 | 0 | 0.89 (0.83-1.00) |
| `final-minus-lesson-planner` | 1 | 0.83 | 0 | 0.61 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.83 |

#### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 3 | 1.09M (938.8k-1.21M) | 57.3k (41.1k-69.3k) | 5.2 (4.0-6.5) | 3.7 (3-4) | 0.93 (0.77-1.04) |
| `final-minus-lesson-planner` | 1 | 805.3k | 41.4k | 3.5 | 3 | 0.63 |

#### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 3 | 189.0k (134.5k-223.8k) | 8.8k (6.0k-10.6k) | 1.2 (1.0-1.4) | 0.7 (0-1) | 0.22 (0.19-0.24) |
| `final-minus-lesson-planner` | 1 | 158.5k | 9.2k | 1.1 | 1 | 0.22 |

#### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 3 | 1.59M (1.37M-1.84M) | 45.9k (32.5k-55.1k) | 5.9 (5.0-6.6) | 9.3 (9-10) | 1.24 (1.07-1.36) |
| `final-minus-lesson-planner` | 1 | 1.25M | 39.6k | 4.8 | 7 | 1.06 |

#### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 3 | 627.3k (484.5k-776.6k) | 8.9k (6.4k-11.1k) | 1.6 (1.5-1.8) | 0 | 0.57 (0.49-0.66) |
| `final-minus-lesson-planner` | 1 | 682.0k | 8.9k | 1.3 | 0 | 0.58 |

#### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 3 | 3.50M (3.40M-3.70M) | 120.8k (86.1k-139.1k) | 13.9 (11.4-15.6) | 13.7 (13-14) | 2.97 (2.51-3.25) |
| `final-minus-lesson-planner` | 1 | 2.90M | 99.1k | 10.8 | 11 | 2.49 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Results on hypothesis-testing-mean

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 0.86 | 0 | 0.71 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.25 |
| `final` | 1 | 0.71 | 0 | 0.60 | 0 | 1.00 | 0 | 1 | 1.00 | 0.00 | 1.00 | 0 | 0.50 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 830.7k | 41.5k | 4.0 | 3 | 0.77 |
| `final` | 1 | 1.13M | 56.2k | 5.5 | 4 | 0.98 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 352.9k | 11.8k | 1.3 | 1 | 0.28 |
| `final` | 1 | 400.5k | 10.0k | 1.3 | 1 | 0.27 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 228.1k | 4.6k | 0.6 | 0 | 0.20 |
| `final` | 1 | 816.9k | 26.4k | 3.2 | 5 | 0.71 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 989.2k | 17.6k | 2.4 | 1 | 0.72 |
| `final` | 1 | 496.5k | 5.6k | 1.0 | 0 | 0.47 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 2.40M | 75.5k | 8.3 | 5 | 1.98 |
| `final` | 1 | 2.85M | 98.2k | 11.1 | 10 | 2.42 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Results on random-variate-generation

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 0.83 | 0 | 0.67 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 0.50 | 0 | 0.50 |
| `final` | 1 | 0.83 | 0 | 0.60 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 0.50 | 0 | 0.75 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.43M | 40.4k | 3.8 | 2 | 0.97 |
| `final` | 1 | 1.70M | 54.3k | 4.8 | 5 | 0.93 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 544.9k | 11.2k | 1.2 | 2 | 0.28 |
| `final` | 1 | 258.0k | 8.8k | 1.0 | 0 | 0.24 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 142.0k | 3.5k | 0.4 | 0 | 0.16 |
| `final` | 1 | 865.0k | 29.1k | 3.5 | 5 | 0.72 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 537.5k | 9.7k | 1.2 | 0 | 0.56 |
| `final` | 1 | 442.0k | 5.1k | 0.8 | 0 | 0.40 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 2.66M | 64.8k | 6.6 | 4 | 1.97 |
| `final` | 1 | 3.26M | 97.2k | 10.2 | 10 | 2.28 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Lesson length

Scored teach-only runs; each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links |
|---|---:|---:|---:|---:|---:|
| `final-minus-lesson-planner` | 1 | 1.00 | 0 | 0.63 | 0 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final-minus-lesson-planner` | 1 | 693.9k | 41.7k | 3.8 | 2 | 0.66 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final-minus-lesson-planner` | 1 | 693.9k | 41.7k | 3.8 | 2 | 0.66 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.
