# Reviews: c3-split

Your quick rounds while you split up the teach job, and then the major review of `c3-split`.
Add one subagent of the teach pipeline per round, so the run before it shows the lesson without it and the run after it shows the lesson with it.
The major review covers the lesson only, and its previous step is `c2-review`.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c2-review/20261129-211457-agent-architecture-m30-r1, the c2-review full run

**My thoughts:**

I think part of the issue with the lesson is that we're trying to address pacing after the material has already been written. Even after two rounds of review and 3.16M tokens, we're still expecting the learner to work through a fairly comprehensive CNC router design problem in six minutes. I would like to introduce a dedicated lesson planner that determines what needs to be taught, what can be left for further reading and how much time should be allocated to each explanation and exercise before the lesson is written. I want the time estimates to account for the learner actually working through the problems rather than just reading them. Ideally this would reduce the amount of revision needed later while preserving the progression from worked examples to independent practice.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-planner.md, tutor/.claude/skills/teach/SKILL.md, tutor/.claude/skills/teach/references/LESSONS.md, tutor/.claude/agents/lesson-reviewer.md
- Why: The writer planned by words and pacing was only checked after writing, so a lesson-planner now decides before any writing what to teach, what to leave for further reading and how many minutes each explanation and exercise needs, including working it out, while keeping the practice progression, and the old rule of 150 words for every requested minute was removed from the teach guide and the lesson reviewer.

### Round 2

**Run:** bench/runs/_live/20261130-032920-agent-architecture-m30-r1, teach only

**My thoughts:**

I think the planner helped to an extent, particularly with allocating 17.5 minutes towards actually working through the material. The factual score also improved from 0.83 to 1.00 while using slightly fewer tokens, which is promising. Though interestingly the lesson grew from 3,027 to 3,345 words throughout the review process despite the planner estimating around 2,920 words. Check 2 for example now requires the learner to do additional calculations and justify what information they would remove, all within the same 1.5 minutes. I would like to introduce a dedicated lesson writer that works from the plan and researched material, with more emphasis on adhering to the word and time budgets throughout both writing and revisions. Rather than continually adding material in response to the reviewer, I want the writer to consider what can be condensed or removed to accommodate those changes without sacrificing the core material or independent practice.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-writer.md, tutor/.claude/skills/teach/SKILL.md
- Why: The lesson outgrew the plan during review and a check gained work without gaining time, so a lesson-writer now writes from the plan and research notes and also makes every revision, holding the word and time budgets by condensing or removing something less important for each addition while keeping the core ideas and the independent practice.

## Major review

**Run:** bench/runs/c3-split/20261130-155823-agent-architecture-m30-r1

**Live tries:**

None for this step. As it is optional according to the checks.

### Lesson

#### Technical correctness and facts

Rating: 4

The lesson now addresses the relationship between context size and processing time, which was something missing from the previous major review. Though it doesn't explicitly distinguish between the model itself retaining nothing between calls and the API not retaining the conversation. The calculations in the final challenge are correct and I like that the assumptions are clearly stated.

#### Pedagogy

Rating: 3

I actually prefer the final 3D printer challenge over the previous CNC router challenge. It's more manageable within seven minutes while still requiring the learner to apply multiple concepts independently. Though the earlier sections feel quite compressed, particularly the 3.5 minutes allocated to explaining tokens, context windows, caching and how information is carried between calls.

#### Alignment with the learning goal

Rating: 5

The examples are still very applicable to the learner's project. I particularly like the Python example showing how information is carried within a session and then saved and loaded into a new session. The distinction between retrieving parts of a long manual and always including a short safety sheet is also a useful design decision for the learner to consider.

#### Overall quality

Rating: 3

While the lesson is considerably shorter, I don't necessarily think it's more digestible. Some explanations feel overly condensed, and interestingly the optional further reading section was expanded partly to satisfy the word count requirement. I would have preferred using that effort to make the core explanations more accessible.

### Compared with the previous step

I don't think splitting the lesson generation process has paid off overall. The planner-only run was promising with a factual score of 1.00 and slightly lower token usage than c2-review. Though in the full c3-split run, the lesson job used 4.34M tokens compared to 3.16M and took 22.2 minutes compared to 13.3 minutes, while the factual score remained at 0.83. The length ratio also dropped from 0.85 to 0.59, which falls below the minimum despite the lesson potentially taking longer than 30 minutes to complete. Interestingly, the main agent ended up making four edits to the final draft itself despite having a dedicated writer responsible for revisions. These are individual runs, but I don't think the improvements we've seen justify the additional complexity.

### What the next step should fix

I would like to remove the dedicated lesson writer and lesson reviewer while keeping the planner for now, since neither the writer nor the reviewer has shown improvements that I think justify their additional costs. Though we haven't tested the planner without the reviewer, so I would like to see how that combination performs while using actual word counts and more realistic estimates of exercise time rather than adding content to meet the minimum as we did with Go further. Another major concern is that teach was able to access keys/0001.json through Bash, so I want file access restrictions enforced through code rather than instructions alone. I also want grading and quiz generation to handle answer keys without exposing them to the main conversation. Finally, I would like to address the recurring issues in tutor-p01, p03, p05 and p06, particularly providing useful guidance without revealing answers, explaining general concepts without unnecessarily withholding information and keeping explanations appropriate for the learner's level.