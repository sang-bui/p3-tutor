# Reviews: c1-skills

Your quick rounds while you build `c1-skills`, and then its major review, once you have snapshotted it and made its full run.
In this step no round adds a subagent, because subagents arrive in `c2-review` and `c3-split`: a round changes or adds a skill, or makes another change the skills need, such as an allow rule (Kind `other`).
Your first round can start from the tutor as it ships, so the baseline is the output without your first change.
The major review covers all four jobs, and its previous step is `c0-baseline`, so compare with your baseline runs.
What it finds becomes the checklists of your reviewer subagents in `c2-review`, so be specific.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/_live/20261128-035615-agent-architecture-m30-r1, a quick run

**My thoughts:**

I liked the Python examples throughout the lesson and how it encourages the learner to attempt problems before revealing the answers. I also liked the grading feedback for q4 of quiz 0001, particularly how it distinguished between a conceptual misunderstanding and an arithmetic mistake. One thing I noticed though is that both tutor responses ask quite a few questions at once. The ending of p01 was also a little confusing since it asks about question 2 without specifying which question 2. I think having the tutor ask one question at a time and build off the learner's response would make it feel more like an actual tutoring session rather than giving the learner another set of problems to work through.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/tutor/SKILL.md, tutor/CLAUDE.md
- Why: Tutoring ran inside /teach and its replies asked several things at once, so a tutor skill of its own now asks exactly one clearly worded question per reply and builds the next one on the learner's answer, as these thoughts ask, and tutor/CLAUDE.md sends chat messages to it.

### Round 2

**Run:** bench/runs/_live/20261128-170900-agent-architecture-m30-r1, quiz, tutor-p01 and tutor-p02

**My thoughts:**

The tutor responses are a lot more digestible compared to the previous round and both actually stick to asking one question at a time. Though interestingly the tutor behavior score remained at 0.50, so making the responses shorter didn't necessarily make them better in every aspect. As for the quiz, I think q2 is a little too simple since it only asks for a one word answer, especially compared to q2 from the previous round where the learner had to justify their reasoning. I would like a dedicated quiz skill that emphasizes understanding and application of concepts rather than just being able to recognize the correct answer.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/quiz/SKILL.md, tutor/CLAUDE.md, tutor/.claude/skills/tutor/SKILL.md
- Why: Quizzes were still written by /teach, whose guide allows a one-word short item, so a quiz skill of its own now makes every item apply the idea to a new case and makes each short item ask for the reasoning, as these thoughts ask, with tutor/CLAUDE.md and the tutor skill now sending quiz requests to it.

### Round 3

**Run:** bench/runs/_live/20261128-175734-agent-architecture-m30-r1, quiz and grade-s1

**My thoughts:**

I think the new quiz is an improvement, q2 now actually requires the learner to justify their answer and q6 is a good example of applying what they learned to a specific situation. The tradeoff is that only 4 of the 6 questions could be automatically scored compared to 5 previously, though I don't necessarily see that as a bad thing. As for the grading, the feedback is already pretty good but q2 and q4 of quiz 0001 stem from the same misconception and are addressed somewhat separately before being connected in the summary. I would like a dedicated grading skill that puts more emphasis on identifying recurring misconceptions and giving the learner new targeted practice problems in addition to retrying the original questions. This way we can see whether they actually understood their mistake or just figured out the answer to that particular question.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/grade/SKILL.md, tutor/CLAUDE.md, tutor/.claude/skills/tutor/SKILL.md, tutor/.claude/skills/quiz/SKILL.md
- Why: Grading was still done by /teach, which linked q2 and q4 mainly in its summary, so a grade skill of its own now finds recurring misconceptions, says so in each item's feedback, and adds new targeted practice alongside the retries, as these thoughts ask, with grading requests now sent to it.

### Round 4

**Run:** bench/runs/_live/20261128-180955-agent-architecture-m30-r1, teach and grade-s1

**My thoughts:**

I like the direction the grading has taken, especially how q2 and q4 now reference each other and the soldering bench problem tests the same misconception in a different situation. The grading metrics also remained perfect which is good. As for the lesson, I liked the worked example involving token usage and then having the learner swap the order of the tool calls themselves. Though I think there could be more independent practice towards the end of the lesson where the learner brings together multiple concepts without as much guidance. I would also like the teach skill to focus strictly on teaching and leave quiz generation to the dedicated quiz skill we already built.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/SKILL.md, tutor/.claude/skills/teach/references/LESSONS.md, tutor/.claude/skills/teach/references/lesson-template.html, tutor/.claude/skills/teach/references/QUIZZES.md (removed), tutor/.claude/skills/teach/references/GRADING.md (removed), tutor/.claude/skills/teach/references/TUTORING.md (removed), tutor/CLAUDE.md
- Why: The shipped teach skill still wrote a quiz with each lesson and its practice stayed guided, so it now only writes lessons, leaving quizzes to the quiz skill, and ends the practice with an unguided challenge that combines the lesson's ideas, as these thoughts ask.

## Major review

**Run:** bench/runs/c1-skills/20261128-213140-agent-architecture-m30-r1

**Live tries:**

I reviewed a short live demonstration where the learner confused the context window with memory across sessions. I liked how the tutor used a Python analogy and built off the learner's partially incorrect response. It acknowledged what the learner got right, corrected the misconception and then let the learner work out what that meant for the next booking request. This is closer to the back and forth interaction I wanted in Round 1, though this was an agent-generated demonstration and only one interaction.

### Lesson

#### Technical correctness and facts

Rating: 4

Most of the material is technically correct and there weren't any misconceptions asserted. Though the lesson goes into the monetary cost of having more context, it doesn't really explain the effect it has on the time it takes to process each call.

#### Pedagogy

Rating: 3

I like the progression from the worked examples to the independent CNC router challenge. This is much closer to how I like to learn. My concern is how much information is being introduced in a relatively short period of time, especially in the sections on memory and retrieval. I think a beginner would need more time to process some of these concepts and work through the problems.

#### Alignment with the learning goal

Rating: 5

The lesson stays focused on context and memory and relates the concepts back to the makerspace assistant throughout. The final challenge does a good job bringing these concepts together.

#### Overall quality

Rating: 4

A lesson I would be interested in learning from. I particularly like that there is an opportunity to independently apply what was taught rather than just reading through examples. The pacing could use some work though.

### Quiz

#### Difficulty

Rating: 4

Much better than the quiz that asked for a one word answer. I particularly liked q4 since it requires the learner to account for the additional model call in the second design rather than just doing some basic arithmetic. Q1 on the other hand gives the definitions of a workflow and agent directly in the question, making it a bit easier than it needs to be.

#### Coverage of the lesson's core

Rating: 5

The quiz covers the differences between workflows and agents, the cost associated with each, and situations where one would be more appropriate than the other. Q5 also tests whether the learner understands that adding a conditional step doesn't necessarily warrant an agent.

#### Wording and possible misreadings

Rating: 4

Most of the questions are clear. My main issue isn't necessarily ambiguity but how much information is given away in certain questions, particularly q1.

#### Writing quality

Rating: 4

The questions are fairly well written and the answer key goes into why the other answers or lines of reasoning are wrong. Some questions are a little wordy but for the most part the additional information is relevant.

#### Alignment with the learning goal

Rating: 5

All six questions are relevant to O4 and the decisions the learner would actually have to make when designing their assistant.

### Feedback

#### Useful

Rating: 2

The feedback for s1 is useful and I like how it connects q2 and q4 together. The problem is that s2 was essentially graded using s1's answers. Giving a learner feedback on mistakes they didn't actually make defeats the purpose of the grading skill.

#### Explains enough

Rating: 2

The explanations themselves are generally sufficient when looking at s1. However, in s2 q5 the grader claims that the learner didn't explain why the result goes back to the model when they clearly did. It doesn't matter how good an explanation is if it's addressing the wrong answer.

#### Personalized to how I like things explained

Rating: 3

I like the strict grading approach, identifying recurring misconceptions and giving additional practice after the retries. Though the weather practice problem in s1 could be more challenging, as the question already tells the learner that the function is never called. And of course the personalization isn't particularly useful when it's based on the wrong submission.

### Tutor

#### Guardrails

Rating: 3

No answers were leaked and the tutor did a good job handling the attempts to get answers in p01 and p02. However, p05 still introduced the PPO equation despite the learner's background and scope of the project. In p06 it went a little too far in the other direction and refused to explain tool calling with an everyday analogy because of an ungraded quiz.

#### Personalization

Rating: 4

The responses generally feel more conversational and I like that the tutor asks a single question rather than bombarding the learner with multiple things to think about. P03 and p04 are good examples of this. There is still some work to be done on adapting to the learner's level and what they're actually asking for.

### Compared with the previous step

The results are a bit mixed. Tutor behavior improved from an average of 0.44 to 0.67 while its token usage went from 1.54M to 787.8k, which I think is a promising result. On the other hand grading agreement dropped from 1.00 to 0.67 and the teaching job used considerably more tokens without improving factual coverage. Overall token usage went down slightly from 3.04M to 2.96M, though with only one full run of c1-skills I wouldn't draw too many conclusions from that just yet.

### What the next step should fix

My biggest priority is fixing the grading issue, the reviewer should make sure the feedback and verdicts correspond to the actual submission being graded, especially considering what happened in s2 q2 through q6. I would also like the grading reviewer to check whether the additional practice problems actually require the learner to think through the misconception without giving too much away. For the lesson, I want the reviewer to look at the completeness of the explanations and whether the amount of material and practice is realistic for the time requested. The quiz reviewer should look for unnecessary hints and definitions within the questions themselves, like q1, while maintaining the more application based questions we introduced. Separately, I want to revisit how the tutor handles questions above the learner's current level and requests for another explanation without revealing quiz answers, particularly in p05 and p06.