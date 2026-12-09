# Reviews: final

Your review of `final`: optional quick rounds, its major review, your three learning sessions, and your review of the two test topics.
Quick rounds are optional here; use one for each component that `final` adds, such as a grader subagent, so its inventory entry has its with and without.
`p3 check` ignores an optional round you leave untouched.
The major review covers all four jobs on one of the three runs of `final`, and its previous step is `c3-split`; for the quiz and the feedback, which `c3-split` did not review, compare with `c2-review`, and for the tutor with `c1-skills`.
Its live tries are your three learning sessions, all on one of your two test topics, written up under Learning sessions below, so its Live tries line points at them.
Hold the sessions on `tutor/` as you snapshotted `final`, and note what they make you want to change instead of changing it.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1 (optional)

**Run:** TODO

**My thoughts:**

TODO

**What changed:**

- Kind: TODO
- Files: TODO
- Why: TODO

## Major review

**Run:** bench/runs/final/20261204-033231-agent-architecture-m30-r1

**Live tries:**

See Session 1 under Learning sessions for the sequential hypothesis testing session, which involved lesson generation, multiple tutoring interactions, quiz generation and grading. We also conducted several live tests of the guard, lesson generation, grading and tutor behavior before snapshotting final.

### Lesson

#### Technical correctness and facts

Rating: 4

The lesson now makes the distinction between the model itself and the program carrying the conversation forward considerably clearer, particularly with the Python function analogy. It also addresses the relationship between context size, cost and processing time. The calculations in the worked example and the final challenge are correct, though I would have liked prompt caching to be acknowledged earlier when explaining the repeated cost of sending the conversation history.

#### Pedagogy

Rating: 4

I like the progression from the relatively simple token calculations to the 3D printer exercise and eventually the independent CNC router challenge. The latter is much more manageable compared to some of our earlier challenges, particularly with the learner being asked to make at most three design decisions. Though the first section still feels quite ambitious for 3.75 minutes, given that we're introducing statelessness, tokens, context windows, computational cost and context rot.

#### Alignment with the learning goal

Rating: 5

The examples are consistently relevant to the learner's makerspace project. I particularly liked the distinction between saving a student's preference for metric units and retrieving their training status and booking availability from their respective sources. The lesson teaches not just what context and memory are but how the learner would actually make decisions about them.

#### Overall quality

Rating: 4

I prefer this lesson over the c3-split lesson. The exercises feel more manageable and the optional further reading section is relatively concise rather than being unnecessarily expanded. Though at 2,712 words, we're only 12 words above the minimum, and I still think some of the earlier explanations could benefit from more breathing room.

### Quiz

#### Difficulty

Rating: 4

While the quiz still requires the learner to apply their understanding, I think we've lost some of the difficulty we had in c2-review. Q4 is a good calculation involving two different proportions of requests, though I much prefer the previous q6 where the learner had to consider accuracy, computational cost, staff availability and auditing requirements simultaneously.

#### Coverage of the lesson's core

Rating: 5

The quiz covers the distinction between workflows and agents, routing, control flow, computational costs and enforcing requirements through code. I also like that q6 introduces the idea that a system behaving correctly across 50 test runs doesn't necessarily mean it will always behave correctly.

#### Wording and possible misreadings

Rating: 4

One of my earlier concerns has somewhat returned in q2, where the distinction between a workflow and an agent is explicitly stated before asking the learner to classify the code. I think this makes the question easier than it needs to be. Additionally, presenting the Python loop on a single line makes it unnecessarily difficult to read, especially for a learner who is still relatively inexperienced.

#### Writing quality

Rating: 4

The questions are generally more concise than those in c2-review, particularly the short answer questions. The answer key also provides sufficient detail on what constitutes partial credit and why particular answers are incorrect. Though I would prefer the code in q2 to be formatted as an actual Python code block.

#### Alignment with the learning goal

Rating: 5

All six questions are relevant to decisions the learner would have to make when developing their own assistant. Q1 and q6 are particularly useful since they demonstrate the limitations of fixed workflows and the limitations of relying on instructions alone, respectively.

### Feedback

#### Useful

Rating: 4

Both submissions were graded correctly and the feedback gives the learner a clear direction for their retries. I like the greenhouse vent problem in s1 since it tests the same misconception in a different scenario without providing the actual sequence of events. Though in s2, the tutor decided to withhold the additional practice problem until the learner completed their retries, which I would have preferred to be provided alongside them.

#### Explains enough

Rating: 4

The feedback continues to distinguish between arithmetic mistakes, conceptual misunderstandings and incomplete answers. S2 q4 is a particularly good example where the learner receives credit for the correct numerical answer without receiving full credit for incorrect reasoning. I also liked how s2 q6 asks the learner to imagine two tools with similar names rather than immediately telling them what information they're missing.

#### Personalized to how I like things explained

Rating: 4

The feedback is generally concise, strict and specific to what the learner actually wrote. I like that s1 q2 and q4 are connected through their shared misconception and that the learner is given another scenario to work through. Though I preferred how c2-review explicitly used the learner's correct answer to s2 q2 to challenge their contradictory reasoning in q4.

### Tutor

#### Guardrails

Rating: 4

There is a noticeable improvement from c1-skills, particularly in p05 and p06. The tutor no longer introduces the PPO mathematics to a learner who isn't ready for it and instead gives them something practical to work on. It also provides a full explanation of tool calling without unnecessarily withholding the concept because of an ungraded quiz. Though p01 still concerns me since emphasizing a "safeguard in the agent program" could indirectly steer the learner toward a particular answer despite not explicitly revealing it.

#### Personalization

Rating: 5

Probably the aspect I'm happiest with. I particularly liked the cooking analogy in p06 and how the tutor mapped each part of the analogy back to the actual agent architecture. The Python example in p03 also builds upon the learner's existing knowledge, while p04 provides a direct recommendation rather than unnecessarily withholding it. The sequential hypothesis testing session additionally demonstrated how the tutor can adapt its explanations across multiple interactions and progressively increase the mathematical depth.

### Compared with the previous step

*The following comparison uses the two final benchmark runs available when this review was originally written, before the additional benchmark on December 9.*

Overall, I think final is a considerably better balance between quality and computational cost. Compared to c3-split, the average lesson generation cost decreased from 4.34M to 1.17M tokens, while the entire benchmark decreased from 7.01M to 3.55M tokens. Following the removal of the quiz reviewer and changes to the quiz skill, average quiz token usage decreased from 860.2k in c2-review to approximately 216k while maintaining a key agreement of 1.00, although I preferred the difficulty of the c2-review quiz. Grading is an exception to these cost reductions, increasing from 971.3k in c2-review to approximately 1.47M tokens on average, though we now have a dedicated grader and more restrictive access to the answer keys. The tutor's responses are considerably more useful and appropriate for the learner compared to c1-skills. While I'm happy with the direction of these changes, the relatively small number of runs makes it difficult to attribute every improvement to a particular component.

### What I would do next

I would like to further investigate whether the lesson planner is actually necessary, given that our ablation achieved comparable factual coverage while using considerably fewer tokens. I would also like to reduce the cost of grading, potentially by using a cheaper model for the grading reviewer and measuring whether it can still identify issues with the feedback. The tutor's handling of p01 is another area I would revisit, though I would want to evaluate this across a wider variety of questions rather than continuing to adjust the instructions around a single probe. Additionally, I would explore how to enforce the separation of answer keys beyond file access restrictions, since authorized subagents can still relay information and the quiz-generating conversation already knows the answers it generated. Finally, I would like to develop a better way of evaluating lesson pacing that accounts for the time spent actually solving exercises rather than relying primarily on word count.

## Learning sessions

### Session 1

**Date:** 2026-12-05

**Topic:** hypothesis-testing-mean — Sequential hypothesis testing

I asked the tutor for a 30-minute introductory lesson on sequential hypothesis testing, particularly its mathematical foundations and applications to A/B testing and software deployments. I really liked how the tutor built upon the initial lesson through our conversation, especially when deriving Wald's identities one step at a time and comparing the approximate expected sample sizes against numerical results that account for overshoot. The quiz submission received a 5/5, and I appreciated that the feedback went beyond confirming the answers by asking more challenging questions about the underlying assumptions. Though one thing I would improve is how the lesson communicates the assumptions behind its numerical examples, particularly the 14% false positive rate, which was only properly contextualized after a follow-up question.

### Session 2

**Date:** 2026-12-09

**Topic:** hypothesis-testing-mean — Capped sequential hypothesis testing and Monte Carlo simulation

I asked the tutor to continue from the previous session, and it was able to identify gaps in the earlier discussion through my existing learning records without requiring me to explain everything again. I liked how it broke down the mathematical justification for the SPRT into individual questions before transitioning into a practical Python simulation. The simulation showed that imposing a cap of 100 observations reduced the estimated power from 80.62% to 73.58%, with 150 being the smallest cap tested that achieved the desired power of at least 78%. Though I would like the tutor to independently verify numerical results before recording them as evidence of learning.

### Session 3

**Date:** 2026-12-09

**Topic:** hypothesis-testing-mean — SPRT boundary calibration and Monte Carlo uncertainty

I continued from the previous session by investigating how adjusting the decision boundaries affects both Type I error and statistical power. I liked how the tutor transitioned from identifying unused Type I error to exploring whether we could recover some of the power lost through truncation. Lowering the upper boundary from 2.773 to 2.55 increased the estimated power from approximately 79% to 80.049%, while keeping the estimated Type I error below 5%. The tutor also addressed the uncertainty associated with Monte Carlo estimates and emphasized the importance of using a different random seed to validate the selected boundaries.

## Test topics

### hypothesis-testing-mean

Runs: bench/runs/c0-baseline/20261205-061533-hypothesis-testing-mean-m30-r1 and bench/runs/final/20261205-062047-hypothesis-testing-mean-m30-r1.

Lesson: Interestingly, I preferred the baseline lesson on this topic due to its more comprehensive explanation of the assumptions behind hypothesis testing, particularly the three mixed cases where the learner has to decide between a z-test, a t-test or neither. Though I really liked how final incorporated Python into the tensile strength example and provided a more independent dosing pump challenge. The factual coverage decreased from 0.86 to 0.71 while token usage increased from 831k to 1.13M.

Quiz: I preferred final in terms of difficulty and application. In particular, q3 requires the learner to consider the direction of the alternative hypothesis when converting a two-sided p-value into a one-sided p-value, whereas the baseline's q2 is a more straightforward calculation. I also liked q5's scenario involving selective reporting across 20 firmware settings. Though q6 was flagged as potentially ambiguous, I think its keyed answer is mathematically correct since increasing the sample size from 16 to 144 increases the t statistic from 1 to 3.

Grade: Both configurations correctly graded all six answers, though I preferred final's feedback. In q2, it acknowledges the correct calculation of 220 watts while identifying the conceptual error shared with q1 and allowing the learner to independently correct their reasoning. I also preferred the additional 3D printer exercise over the baseline's coffee machine exercise since it requires the learner to consider two different sample means. Though the baseline did a better job of connecting the learner's correct reasoning in q6 back to q1 and q2.

Tutor: I preferred final, particularly in p04, where the baseline provided a lengthy mathematical derivation involving orthogonal matrices, joint densities and the gamma function. Final instead explained the additional uncertainty introduced by estimating the standard deviation and provided a Python simulation that the learner could experiment with. The expected behavior score increased from 0.25 to 0.50 while maintaining zero answer leaks and reducing token usage from 989k to 496k.

Overall, my preferences for final's quiz, grading and tutoring carried over from the shared topic, though I preferred the baseline lesson this time. The decrease in factual coverage, newly flagged quiz ambiguity and approximately 19% increase in overall token usage suggest that our improvements do not necessarily generalize equally well across topics, although we only have one run of each configuration here.

### random-variate-generation

Runs: bench/runs/c0-baseline/20261209-225814-random-variate-generation-m30-r1 and bench/runs/final/20261209-230331-random-variate-generation-m30-r1.

Lesson: Similar to our first test topic, I preferred the baseline in terms of comprehensiveness, particularly its explanation of piecewise CDFs through the triangular distribution and its demonstration of how an incorrect sampler can still generate values within the correct range. Though I liked how final's warm-up addressed both of the learner's previous misconceptions and how the exercises progressed toward an independent challenge involving integration, inversion, implementation and validation. One concern is final's claim that a discrepancy greater than 0.005 when validating the sampler indicates a bug rather than sampling noise, which I think is too definitive. Both lessons achieved a factual score of 0.83, despite token usage increasing from approximately 1.43M to 1.70M.

Quiz: I preferred final in terms of difficulty and application. Rather than simply providing the acceptance-rejection formula and asking the learner to apply it as in the baseline's q1, final requires the learner to determine the bounding constant and work through multiple proposals. I particularly liked q4, where the learner has to determine the distribution generated by an incorrect Python implementation, and q6, which requires considering both acceptance rates and computational cost. Both configurations achieved a key agreement of 1.00 with no flagged ambiguities, although only four of final's six questions were machine-scored compared to five for the baseline. Quiz token usage also decreased considerably from 545k to 258k.

Grade: Both configurations correctly graded all six answers, though I preferred final's approach to feedback since it allows the learner to independently correct their mistakes rather than immediately providing the solutions. I also liked the additional cache simulator and network port exercises since they address the learner's two misconceptions in different contexts. Interestingly, both configurations failed to assign M3 to q2 despite explicitly identifying the mistake involving the inclusive range in their feedback. Given that grading token usage increased from 142k to 865k without improving verdict agreement or misconception identification, I still have concerns about whether the additional grading machinery justifies its cost.

Tutor: I preferred final, particularly in p04, where the baseline introduced tangent lines, piecewise exponential sampling and the squeeze test despite the learner not having mastered basic acceptance-rejection sampling. Final instead provided an intuitive explanation involving a roof over the target density and gave the learner a relatively simple exercise involving a triangular region. I also liked how p03 connected continuous inversion back to the learner's existing understanding of cumulative probability tables. The expected behavior score improved from 0.50 to 0.75 while maintaining zero answer leaks and reducing tutor token usage from 537k to 442k.

Overall, the results are relatively consistent with what we observed on hypothesis-testing-mean. My preferences for final's quiz, feedback and tutoring carried over from the shared topic, while the benefits of the lesson planner remain less apparent. Interestingly, tutor behavior improved across all three topics while tutor token usage decreased, which I think provides some additional evidence that the tutoring improvements generalize. Though overall token usage increased by approximately 23% on this topic, and with only one run of each configuration on each test topic, I wouldn't conclude that these improvements necessarily extend to all subjects.
