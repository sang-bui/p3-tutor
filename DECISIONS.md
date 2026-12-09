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

I think the change that made the biggest difference was introducing the dedicated tutor skill in Round 1, particularly having it ask one question at a time. The responses in p01 and p02 went from 242 and 266 words to 110 and 81 words respectively, making the interactions a lot more digestible despite the behavior score remaining at 0.50. Interestingly, the full benchmark showed an improvement in tutor behavior from 0.44 to 0.67 while using nearly half the tutor tokens and maintaining zero answer leaks. Though I can't attribute all of that improvement to this one skill since the full comparison also includes the other skill changes and my personal preferences.

---

## 2. Step 2: which review loop earned its cost

In `c2-review` you put reviewers on teach, quiz and grade.
Which loop earned its cost and which did not?
For each of the two, give what it cost in tokens against `c1-skills` and one thing its reviewer caught, or say that it caught nothing.

I think the grading loop was worth the additional 719.6k tokens because in s1 the reviewer caught that the retry hint for q4 was giving away part of the answer to q5, which was then reworded. That being said, we still haven't shown that the reviewer can catch the wrong-student mix-up we had before. The lesson loop on the other hand used about 1.55M more tokens, nearly doubling its usage, and although it caught an incorrect caching calculation in the CNC router challenge, I don't think it was worth the additional cost. Our facts score stayed at 0.83 and we still had issues with pacing.

---

## 3. Step 3: whether splitting the teach job paid

`c3-split` splits the teach job across subagents.
Did the lesson get better by your own ratings, and what did the split cost against `c2-review`?
Say in one sentence whether you would pay that price again.

I don't think splitting the teach job paid off, with three of my ratings remaining the same and overall quality dropping from a 4 to a 3. While I preferred the new 3D printer challenge, some of the explanations felt overly condensed and pacing was still an issue. The lesson job used an additional 1.18M tokens (3.16M to 4.34M) and took 8.9 minutes longer while the factual score remained at 0.83. Based on these runs, I wouldn't pay that price again, though I do think the planner is worth exploring separately from the dedicated writer.

---

## 4. `final`: what you kept, what you dropped, and a change that did not pay

Which components did `final` keep and which did it drop, and what rule did you use to decide?
Then name one change anywhere on the ladder that did not pay off: what you expected, what you measured, and what you did about it.

I kept all four dedicated skills, the lesson planner, the grader and the grading reviewer, while removing the quiz reviewer, lesson reviewer and lesson writer and introducing the guard hook. My general rule was to evaluate whether the improvements I observed in the reviews and benchmark results justified the additional computational cost and complexity, while also considering the separation of access to answer keys. One change that didn't pay off was introducing the dedicated lesson writer in c3-split, which I expected to improve pacing and adherence to the planner's word budgets. Instead, compared to c2-review, lesson generation increased from 3.16M to 4.34M tokens, factual coverage remained at 0.83 and my overall lesson rating dropped from a 4 to a 3, so I removed the writer and returned the responsibility of writing the lesson to the main agent.

---

## 5. The ablation

Which component did you remove, and what did you predict would happen to quality and to cost before you ran it?
Then the result, with the numbers of the ablation's run beside `final`'s, and what one run lets you claim and what it does not.

I decided to remove the lesson planner since its individual contribution to lesson quality hasn't really been established. My prediction is that the factual score will remain relatively similar, though I expect the lesson to be somewhat less organized in terms of pacing and the progression of exercises. I also expect a reduction in token usage and generation time since the main agent will be responsible for both planning and writing without the additional subagent call.

The initial ablation was consistent with my prediction in terms of factual correctness and cost, achieving a factual score of 1.00 compared to final's original two-run average of 0.92 while using 694k instead of 1.17M tokens and taking 3.8 instead of 5.8 minutes. Though the results didn't establish whether removing the planner negatively affected pacing or exercise progression, and with only one ablation run at the time, I couldn't conclude that the planner was unnecessary across different lessons.

After conducting an additional full ablation run and a third run of final, the ablation achieved a factual score of 0.83 while using 805.3k teach tokens and taking 3.5 minutes, compared to final's updated averages of 0.94, 1.09M tokens and 5.2 minutes. While both ablation runs were less expensive and took less time, their factual scores fall within the observed range of final's three runs, so I still don't think we have sufficient evidence to establish the planner's individual contribution to lesson quality.

---

## 6. Your blind picks against your open reviews

You reviewed `final` openly, knowing you built it, and then compared it with `c0-baseline` blind.
Give the blind tally for each job, and say where it agreed with your open reviews and where it did not.
Where they disagreed, say what you think happened.

In the blind comparisons, I preferred final in 2 of 2 lesson comparisons, 2 of 2 quiz comparisons, 16 of 24 grading comparisons with 3 ties, and 10 of 12 tutor comparisons. This was generally consistent with my open reviews, particularly my preference for more independent practice, targeted feedback and explanations appropriate for the learner's level. Interestingly, I still preferred some of the baseline's grading responses, particularly how they connected the learner's understanding in s2 q2 to their incorrect reasoning in q4, which was something I also preferred about c2-review in my open review. Though I could recognize the configurations in most comparisons, particularly all four lesson and quiz comparisons, so I don't think the blind comparisons completely eliminated the possibility of bias.

---

## 7. The test topic

You tuned the tutor on the shared topic only.
On your test topic, did `final` still beat `c0-baseline`, and was the gain smaller, the same, or larger than on the shared topic?
Give one number or one quote from each config's output on it.

The results on hypothesis-testing-mean were considerably more mixed, with tutor behavior improving from 0.25 to 0.50 compared to the larger improvement from 0.44 to 0.92 on agent-architecture (0.89 after the third run of final). Factual coverage actually decreased from 0.86 to 0.71, and I preferred the baseline's more comprehensive explanation of the assumptions behind hypothesis testing. Though I preferred final's response to p04, where it provided an intuitive explanation and a Python simulation rather than the baseline's lengthy derivation involving orthogonal matrices and the gamma function, while overall tutor token usage decreased from 989k to 496k. Given the disagreements in our judge check and having only one run of each configuration on this topic, I think there is some evidence of generalization, particularly in tutoring, but not to the same extent as on the shared topic.

---

## 8. The judge check

The bench's judge scored your lessons' facts and your tutor's replies.
Label ten of the items it judged yourself, before you look at its verdicts.
On how many of the ten did you agree with it, and what was one disagreement about?

The ten labels agreed with the judge on 8 of 10 decisions, with 4 of 5 agreements for both tutor behavior and lesson facts. In final's p03, I considered the explanation of the assumptions sufficient, though I understand the judge's reasoning that the tutor didn't provide a concrete way for the learner to assess those assumptions. Interestingly, the opposite occurred with the baseline's F2.4, where the judge accepted the explanation of the t-distribution despite the lesson not explicitly stating that the distribution holds under the null hypothesis. These disagreements could eliminate the difference in factual coverage on our test topic and increase final's tutor behavior score from 0.50 to 0.75, which makes me hesitant to draw strong conclusions from the automated scores alone.

---

## 9. The stretch

What you tried, what it showed, and the one number that says so.
For the length study, give the outcome your `PREREG.md` rule points to.
If you did not take a stretch, write "No stretch."

For cheaper-tutor, I replaced Sonnet with Haiku for the grading reviewer, with the configuration saved in configs/cheaper/ and my assessment in reviews/cheaper-tutor.md. Interestingly, when comparing the original two runs of each configuration, the average list-price equivalent cost of grading decreased from $1.32 to $0.81 (approximately 39%) despite token usage increasing from 1.47M to 1.87M. Including the third run of final reduces the estimated cost savings to approximately 35% ($1.24 to $0.81), while token usage increases from 1.59M to 1.87M. Though verdict agreement remains at 1.00 across all three final runs compared to 0.75 for cheaper due to an invalid JSON file that neither the reviewer nor the main agent caught. While I found the feedback quality relatively comparable, I would keep Sonnet for now and introduce deterministic validation before conducting a larger experiment, since two runs of the cheaper configuration aren't sufficient to establish whether the cheaper reviewer is inherently less reliable.