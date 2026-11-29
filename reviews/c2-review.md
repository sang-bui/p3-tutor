# Reviews: c2-review

Your quick rounds while you build the review loops on teach, quiz and grade, and then the major review of `c2-review`.
Add one reviewer subagent per round, so the run before it shows the output without it and the run after it shows the output with it.
The major review covers the lesson, the quiz and the feedback, and its previous step is `c1-skills`.
Say in it whether the problems your `c1-skills` review found are gone.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c1-skills/20261128-213140-agent-architecture-m30-r1, the c1-skills full run

**My thoughts:**

I think the grading reviewer should be the first one we introduce given how much the grading agreement dropped from 1.00 to 0.67. In s2 q5 for example, the learner was told they didn't provide a reason when they clearly did. I would like the reviewer to independently verify that each verdict, misconception and piece of feedback corresponds to the actual submission being graded. I also want it to check whether the additional practice problems test the learner's understanding without making the answer too obvious, like the weather problem in s1. The feedback structure itself is something I would like to preserve, assuming we can make the grading more reliable.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grade-reviewer.md, tutor/.claude/skills/grade/SKILL.md
- Why: In the c1 run s2 was graded from the wrong answers and a practice stem gave its point away, so a grade-reviewer with a fresh context now judges the named submission on its own, checks the draft's verdicts, misconceptions, feedback and practice against it, and the grade skill drafts in drafts/, waits for the review, revises with at most two reviews and records them in review-records/, keeping the same feedback structure.

### Round 2

**Run:** bench/runs/_live/20261128-233624-agent-architecture-m30-r1, grade-s1, grade-s2 and quiz

**My thoughts:**

The grading agreement is back to 1.00 for both submissions which is good, though interestingly the reviewer didn't actually have to catch the submission mix-up this time. I do like how it identified some of the overly revealing hints and made the 3D printer practice problem in s1 less obvious by having the learner reason through the actual Python code. My concern is the increase from 251.7k to 1.12M tokens for grading, especially considering neither final revision was reviewed again. As for the quiz, q1 no longer provides the definitions upfront even without a reviewer, and I particularly liked q6 since it requires the learner to consider a combination of architectures. Though I preferred q4 from the previous run since it required a little more reasoning. I would like to introduce a quiz reviewer that checks for ambiguity, unnecessary hints and whether the questions actually require applying the concepts rather than just recognizing them.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/quiz-reviewer.md, tutor/.claude/skills/quiz/SKILL.md
- Why: These thoughts ask for a reviewer of ambiguity, unnecessary hints and real application, so a quiz-reviewer with a fresh context now takes each draft before seeing its key and checks those along with difficulty, coverage, alignment, writing and the key, and the quiz skill revises with at most two reviews, keeps each pass in drafts/ and records the loop in review-records/.

### Round 3

**Run:** bench/runs/_live/20261129-001824-agent-architecture-m30-r1, quiz only; the lesson to compare is in bench/runs/c1-skills/20261128-213140-agent-architecture-m30-r1

**My thoughts:**

I do think the quiz reviewer helped quite a bit, particularly with q4 where the incorrect options now have some branching of their own and the correct option isn't as obvious. I also really like what was done with q5, having the learner work backwards from a budget rather than just calculating the difference in model calls. Though going from 235.3k to 792.2k tokens is a considerable increase with no improvement in the objective checks, and once again the final revisions weren't independently reviewed.

As for the lesson, my main concerns are still completeness and pacing. The sections on memory between sessions and retrieval introduce quite a few concepts within just 9 minutes, not including the later exercises. I would like the lesson reviewer to check whether the explanations sufficiently cover the concepts and their implications, such as the effect of context size on processing time, and whether the learner realistically has enough time to understand and apply the material. I do want to preserve the progression from worked examples to the independent challenge though.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-reviewer.md, tutor/.claude/skills/teach/SKILL.md, tutor/.claude/settings.json
- Why: These thoughts ask for a reviewer of completeness, implications and realistic pacing that keeps the practice progression, so a lesson-reviewer with a fresh context now runs four separate reviews (correctness and facts, pedagogy with those checks, alignment, overall quality), and the teach skill drafts in drafts/, revises with at most two reviews, records them in review-records/ and copies the final draft into lessons/ with a newly allowed cp from drafts/.

## Major review

**Run:** bench/runs/c2-review/20261129-211457-agent-architecture-m30-r1

**Live tries:**

I reviewed a short grading demonstration where the learner correctly answered both of their retries but repeated the original misconception in the additional practice problem. I particularly liked that the tutor recognized this and generated another problem rather than assuming the learner understood the concept just because they corrected their original answers. The grading reviewer also caught an incorrect verdict on q4 and a few issues with the feedback before passing the second review. Though the feedback on the retries wasn't independently reviewed, and this was an agent-generated demonstration rather than an actual learning session.

### Lesson

#### Technical correctness and facts

Rating: 4

Interestingly, the lesson is still missing the explanation of how increasing the amount of context affects the processing time of each call, despite this being addressed in our earlier lesson reviewer test. Most of the material is technically correct though and the calculations in the worked examples make sense.

#### Pedagogy

Rating: 3

I really like the addition of the self-checks before revealing the solutions, particularly in the independent CNC router challenge. It gives the learner an opportunity to reconsider their own answer before comparing it with the solution. Though pacing is still an issue. Two minutes for the context window section and five minutes for everything covered under retrieval and notes seems a little ambitious for someone learning these concepts for the first time.

#### Alignment with the learning goal

Rating: 5

Everything is fairly relevant to the learner's project. I particularly like how the final challenge introduces the possibility of different teammates continuing the same project across sessions, which requires the learner to think beyond simply saving information for an individual user.

#### Overall quality

Rating: 4

A well structured lesson with useful diagrams, Python code and opportunities to practice throughout. I would probably enjoy learning from this, just not within 30 minutes.

### Quiz

#### Difficulty

Rating: 5

A noticeable improvement. I particularly liked q3 where one of the incorrect options actually enforces a rule through Python, but not the correct rule. Q6 is probably my favorite since the learner has to consider multiple constraints and make a decision despite the agent performing better in terms of accuracy.

#### Coverage of the lesson's core

Rating: 5

The quiz covers control flow, routing, enforcing rules through code, computational cost and the tradeoffs between workflows and agents. There is a good variety in how these concepts are tested.

#### Wording and possible misreadings

Rating: 4

The issue I had with q1 in the previous major review is no longer present. The learner actually has to know the distinction between an agent and a workflow. Though q5 is quite lengthy and I think some of the information could be presented more concisely without making the question easier.

#### Writing quality

Rating: 4

I like the amount of detail in the answer key, especially how q6 distinguishes between the actual reason for choosing the workflow and simply choosing it because it's cheaper. Some of the questions could be more concise though.

#### Alignment with the learning goal

Rating: 5

The questions are very applicable to the decisions the learner would have to make when designing their own assistant. Q5 and q6 in particular feel more like engineering decisions than questions testing whether someone memorized a definition.

### Feedback

#### Useful

Rating: 4

Much better than the previous run. Both submissions were graded correctly this time and the feedback actually corresponds to what the learner wrote. I especially like how s2 q2 is used to make the learner reconsider the reasoning they gave in q4.

#### Explains enough

Rating: 4

The distinction between a conceptual misunderstanding and an arithmetic mistake is still there. In s2 q4 the learner is given credit for getting the correct number while being asked to reconsider their reasoning. The feedback is generally concise without immediately providing the full solution.

#### Personalized to how I like things explained

Rating: 4

I like the strict grading, connections between questions and having the learner retry their answers before moving on to additional practice. The email password problem in s1 is particularly interesting since it applies the same misconception in a different context. The inventory problem in s2 is a bit less challenging though, especially since it explicitly mentions that the script prints the reply and exits without doing anything else.

### Compared with the previous step

The biggest improvement is undoubtedly the grading, with verdict agreement going from 0.67 to 1.00 and the false wrong rate going from 0.40 to 0.00. Though the submission mix-up didn't occur in the first place this time, so I still don't know whether the reviewer would have caught it. Qualitatively I think the quiz has improved quite a bit despite the objective checks remaining the same. Unfortunately the lesson still suffers from both of the issues I brought up in my previous major review, completeness and pacing, while its token usage nearly doubled from 1.61M to 3.16M. Overall token usage increased from 2.96M to 5.69M, which makes me question whether all three reviewers are worth keeping. Tutor behavior also dropped from 0.67 to 0.33 despite no changes being made to the tutor skill, which is another reason to be careful about drawing conclusions from individual runs.

### What the next step should fix

I would like to separate the planning and writing of the lesson so that there is more thought put into what can realistically be taught and practiced within the requested time before the lesson is even written. The planning agent should allocate time for actually solving the problems rather than just reading the material, particularly something like the six minute CNC router challenge. I also want to see whether separating the research and writing responsibilities can improve factual completeness without consuming as many tokens. Another concern is that the final lesson and quiz revisions weren't independently reviewed, so I would like to explore a more efficient way of verifying the final output. Ideally we can accomplish this while maintaining the progression from worked examples to independent practice that we've developed so far.
