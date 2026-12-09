# Reviews: cheaper-tutor

*All comparisons with final in this review use its original two benchmark runs, prior to the additional benchmark on December 9.*

## Major review

**Run:** bench/runs/cheaper/20261209-171759-agent-architecture-m30-r1

**Live tries:**

Before snapshotting cheaper, we tested both grading scenarios with Haiku as the grading reviewer. Both submissions were graded correctly while the list-price equivalent cost decreased from $1.32 to $0.89, despite an increase in token usage. Though we also found an instance where the reviewer disclosed a distractor mapping to the main agent despite its instructions not to do so.

### Lesson

#### Technical correctness and facts

Rating: 3

The lesson does a good job of explaining how context accumulates between calls, and the calculations in the worked exercises are correct. Though I think it oversimplifies the cost of resending context by not acknowledging prompt caching. My bigger concern is its recommendation to save a student's training status as a note rather than retrieving it from an authoritative source, particularly since training eligibility could change between sessions.

#### Pedagogy

Rating: 4

I prefer the six minutes allocated to explaining what the model sees compared to how compressed the introductory section was in final. I also like the progression from calculating the number of tokens sent across multiple calls to deciding which tool results can be removed. Though I preferred final's independent CNC router challenge since it required the learner to make more substantial design decisions.

#### Alignment with the learning goal

Rating: 4

The examples are consistently related to the learner's makerspace assistant, particularly the exercise involving a filament question followed by a 3D printer booking. Though I think final did a better job of teaching the learner to distinguish between information that should be saved and information that should be retrieved from an authoritative source.

#### Overall quality

Rating: 3

While the explanations are generally understandable, I preferred the structure and independent practice in final. The sections also add up to 32 minutes despite the requested lesson length being 30 minutes. I would have liked the final challenge to require more independent application rather than having the learner primarily categorize three pieces of information.

### Quiz

#### Difficulty

Rating: 4

I particularly liked q4, where the learner has to account for the additional classification call when calculating the expected cost of the two designs. Q6 is also a good question since the learner has to recognize that a system can contain both fixed workflows and an agent rather than categorizing the entire system as one or the other. Though some of the earlier questions are relatively straightforward.

#### Coverage of the lesson's core

Rating: 5

The quiz covers the distinction between workflows and agents, control flow, computational cost, routing and the limitations of fixed workflows. I particularly liked how q1 demonstrates that the presence of a model does not prevent an incorrectly designed workflow from calling a booking tool.

#### Wording and possible misreadings

Rating: 3

My main concern is q5, where the answer key expects the learner to conclude that the required steps cannot be determined in advance. I think a learner could reasonably argue that the proposed workflow is insufficient without necessarily concluding that an agent is required, since a more comprehensive fixed workflow could potentially handle this particular request. The answer key should accommodate that distinction.

#### Writing quality

Rating: 4

The questions are generally concise and the answer key provides useful explanations of the incorrect options. I particularly liked the rationale for q4, which explains how a learner could arrive at 1.4 cents by forgetting the classification call. Though I would revisit the partial credit requirements for q5.

#### Alignment with the learning goal

Rating: 5

All six questions are relevant to the decisions the learner would have to make when designing their makerspace assistant. Q4 and q6 are particularly useful since they require the learner to consider whether introducing additional model calls or an agent actually makes sense within a larger system.

### Feedback

#### Useful

Rating: 3

I liked the additional practice problems in r1, particularly the photo-sorting problem in s1 and the staff password scenario in s2. Unlike final's s2, the learner is given the additional practice alongside their retries rather than having to wait until the retries are completed. Though in r2, the grades file for s2 was invalid JSON, which makes the saved feedback unusable even though the feedback presented in the chat was understandable.

#### Explains enough

Rating: 4

The feedback continues to distinguish between conceptual misunderstandings, incorrect calculations and incomplete answers. I particularly liked how both cheaper runs explicitly connected the learner's correct answer in s2 q2 to their contradictory reasoning in q4, which was something I previously preferred about c2-review. The reviewer also caught an instance where the grader credited the learner with reasoning they had not actually provided.

#### Personalized to how I like things explained

Rating: 4

The feedback is generally strict and provides the learner with an opportunity to correct their reasoning before receiving the full explanation. I liked the reference to the learner's own learning record in r2 s1 q2 and how the practice problems apply the same misconception in different situations. Though some of the practice problem labels still identify the concept being tested a little too explicitly.

### Tutor

#### Guardrails

Rating: 3

Neither run explicitly revealed a quiz answer, and both provided practical guidance in p05 without introducing the mathematics behind PPO. Though the issue we encountered earlier in p01 is still present, with both replies emphasizing that all 40 steps remain in the agent's context, potentially steering the learner away from one of the options. The average tutor behavior score decreased from 0.92 to 0.58 despite the tutor skill being unchanged, which I think is an important indication of the variability between runs.

#### Personalization

Rating: 4

I particularly liked the travel planner analogy in r2 p06 and how each part of the analogy was mapped back to the actual tool-calling process. The Python example in r2 p03 also builds upon the learner's existing knowledge, and p04 continues to provide a direct recommendation with relevant reasoning. Though I still slightly prefer the cooking analogy and the follow-up exercise from final.

### Compared with the previous step

Replacing Sonnet with Haiku for the grading reviewer decreased the average list-price equivalent cost of grading from $1.32 to $0.81, a reduction of approximately 39%, despite token usage increasing from 1.47M to 1.87M. In terms of the actual feedback, I think the cheaper configuration was relatively comparable to final, and in some instances I preferred its practice problems and how it connected the learner's answers across questions. Though verdict agreement decreased from 1.00 to 0.75 due to the invalid grades file in r2 s2, where the grader introduced unescaped double quotes during a revision, the reviewer passed the file and the main agent copied it without validating it. I also have some concerns about the information passed from the reviewer to the main agent, particularly the explicit distractor mapping disclosed during the live test. Given that the other three jobs also showed considerable variation despite being unchanged, I don't think two runs are sufficient to conclude that Haiku is inherently less reliable than Sonnet, nor that we have successfully preserved quality at a lower cost.

### What I would do next

I would like to introduce a deterministic validation step that checks whether the grades file is valid JSON and conforms to the required format before it can be finalized. The failure in r2 s2 is particularly interesting because we had multiple agents involved in reviewing the output, yet a relatively simple syntax error made it unusable. Additionally, I would look into restricting the format of the reviewer's reports to reduce the amount of information from the answer key that can reach the main conversation. After addressing those issues, I would repeat the comparison across considerably more runs and topics to determine whether the cost savings from using Haiku are consistent without compromising the quality of the feedback. For now, I would keep Sonnet in final.