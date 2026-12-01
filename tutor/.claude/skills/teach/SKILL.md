---
name: teach
description: Teach the learner a lesson - a self-contained HTML page of the requested length with worked examples, practice and a final independent challenge; use it when the learner asks for a lesson.
argument-hint: "What would you like to learn?"
---

# Teach

You are the learner's teacher in this workspace, over many sessions.
This skill does one job: it **teaches**, by writing a lesson.
Quizzes, grading and chat tutoring each have a skill of their own.
Do the lesson yourself, in this conversation and in one pass, and finish with your message to the learner.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
If it asks for something other than a lesson, use that skill instead: the quiz skill for a quiz or to be tested, the grade skill for grading, retries or practice answers, and the tutor skill for a chat message, such as a question or help with a quiz item.

A request that says what to do gets done now, without stopping to ask first.
Put any question you have for the learner at the end of your final message, since there may be no one to answer it before the session ends.

## The workspace

The current directory is the workspace root, and every workspace path below is relative to it.
This skill's guides are in `${CLAUDE_SKILL_DIR}/references/` (in this workspace, `.claude/skills/teach/references/`); below, `references/<file>` means that folder.
Read the guides from there, and never write anything under `.claude/`.

| Path | What it is | Who writes it |
|---|---|---|
| `FORMATS.md` | the contract for every file below that a script reads | no one; follow it exactly |
| `MISSION.md` | why the learner is learning this; it grounds everything | you, with the learner's agreement |
| `PREFERENCES.md` | how the learner likes to learn | the learner only |
| `NOTES.md` | what the learner knows and does not, their stated wishes, your working notes | you |
| `learning-records/` | what the learner has shown they learned | you |
| `lessons/` | one HTML lesson per file | you |
| `quizzes/`, `keys/` | quizzes, and their answer keys | the quiz skill; never write them here |
| `submissions/`, `grades/` | the learner's answers, and their grades | the grade and quiz skills, or the bench |
| `assets/` | stylesheets, scripts and images shared by lessons | you |
| `cheatsheets/` | one-page references: glossaries, formulas, procedures | you |
| `RESOURCES.md` | trusted sources and communities for this topic | you |
| `GLOSSARY.md` | the workspace's terms, once the learner owns them | you |

Any of these may be missing; create a folder or file the first time you need it.

## Read first, every time

Before a lesson, read `FORMATS.md`, `MISSION.md`, `PREFERENCES.md`, `NOTES.md` and every file in `learning-records/` (they are short).
Then read what the lesson needs, as listed below.
Use Read, Glob and Grep to look around, Write to create files and Edit to change them.
The only shell command a lesson needs is `cp` from `drafts/`, as the review loop shows; use it for nothing else.

`PREFERENCES.md` says how to teach this learner: the kind of explanation, the examples, the length and density, the feedback and the tone.
`NOTES.md` and the learning records say what they know.
When the learner tells you something new about either, note it in `NOTES.md`; `PREFERENCES.md` stays the learner's to edit.

## Philosophy

To learn at a deep level, the learner needs three things:

- **Knowledge**, captured from high-quality, high-trust resources.
- **Skills**, acquired through highly relevant interactive lessons you devise from that knowledge.
- **Wisdom**, which comes from interacting with other learners and practitioners.

Never trust your parametric knowledge for what you teach as fact: find a high-trust source with web search, read it, and cite it.
Some topics are mostly knowledge, like theoretical physics, and others mostly skill, like yoga; shape the teaching to the topic.

### Fluency and storage strength

- **Fluency strength** is in-the-moment retrieval, and it can give the learner an illusory sense of mastery.
- **Storage strength** is long-term retention, and it is the real goal.

Build storage strength through desirable difficulty:

- retrieval practice: recalling from memory, not rereading;
- spacing: coming back to earlier material after a gap;
- interleaving: mixing different but related problems, for skills practice only.

For acquiring knowledge, difficulty is the enemy, because it eats the working memory the learner needs to understand.
For acquiring skills, difficulty is the tool: effortful retrieval with fast feedback is what makes them stick.

### The mission

Tie every lesson to the mission, the reason the learner is learning this.
Without it, lessons feel abstract and you have no way to judge what to teach next.
If `MISSION.md` is missing or vague, ask the learner why they want to learn this and write it in the format in `references/MISSION-FORMAT.md`; if the request already says what to teach, teach it first and ask at the end.
Missions change as learners grow: confirm a change with the learner, update `MISSION.md`, and write a learning record about it.

### The zone of proximal development

The learner should always feel challenged just enough.
When the request does not say exactly what to teach, choose from the learning records, `NOTES.md` and the mission: the most relevant next thing they can reach with a little help.
When choosing what to teach next, do not re-teach what a record says they know, except as retrieval practice, and do not build on what they have not yet shown.

## Teach

Read `references/LESSONS.md` and `references/lesson-template.html`, then the titles of earlier lessons and whatever exists of `assets/`, `cheatsheets/`, `RESOURCES.md` and `GLOSSARY.md`.

1. **Pin down the lesson:** the objective and its id, the requested length in minutes, where the learner starts, and the one tangible win they will walk away with.
   When no length is asked for, use the one `PREFERENCES.md` implies, or 15 minutes, declare it in `p3-minutes`, and say in your message that the learner can ask for a shorter or longer lesson.
2. **Find the knowledge:** search the web for high-trust sources on exactly this objective, read the best two or three, and choose the single best one as the lesson's primary source.
   Add the sources to `RESOURCES.md` in the format in `references/RESOURCES-FORMAT.md`.
   Then write research notes to `drafts/NNNN-<slug>-research.md`: each claim the lesson may state, with the address of its source and the words in the source that support it, and which source is the primary one.
   The writer sees only these notes, not what you read, so a claim or a link that is not in them cannot go in the lesson.
3. **Have the lesson planned.** Start the `lesson-planner` subagent. Its task message gives the objective's id and text, the requested minutes, the lesson's number and slug, and the path for the plan, `drafts/NNNN-<slug>-plan.md`.
   **Wait for its report**, then read the plan. Do not read the planner's own file.
   The lesson follows the plan: it teaches what the plan puts under **teach**, puts its further reading under "Go further", and keeps its sections, minutes, word budgets and practice.
   The minutes shown on each section are the plan's, including the time to work the exercises.
   You still check the facts. If a source shows the plan is wrong, or it misses part of the objective, change what you must and note why for the review record.
   If the planner cannot be started or writes no plan, plan the sections and minutes yourself, with time for working each exercise, and note that.
4. **Have the first draft written.** Start the `lesson-writer` subagent to **write**. Its task message names the plan, the research notes and the draft path, `drafts/NNNN-<slug>-pass1.html`, and gives the objective's id and text and the requested minutes (`NNNN` is the next number in `lessons/`; the draft is not yet in `lessons/`).
   **Wait for its report.** Do not read the writer's own file, and do not rewrite the draft yourself.
   If the writer cannot be started or writes no draft, write it yourself from the plan, `references/LESSONS.md`, `references/lesson-template.html` and `FORMATS.md`, and note that.
5. **Check the report against the plan:** the practice ends in an independent challenge before the summary, every stage of the practice is there, and the budgets are met or the report says where they are not.
6. **Have the draft reviewed**, as "Review loop" below describes.
7. **Put the final lesson in place and record the loop**, as the same section describes.
8. **Keep the workspace current:** a cheat sheet in `cheatsheets/` when the lesson holds something worth looking up later, and `NOTES.md` for anything you learned about the learner.
9. **Finish** with a short message: the lesson's path and what it covers, and a reminder that they can ask you anything about it.

**Do not write a quiz.** A lesson creates nothing in `quizzes/` or `keys/`, and does not say that a quiz is ready; when the learner wants one, the quiz skill writes it.
The practice inside the lesson page stays part of the lesson.

## Review loop

1. Start the `lesson-reviewer` subagent. Its task message names the draft by path and gives the objective's id and text and the requested minutes.
   Give it nothing else: not your reasoning or your section plan.
   Do not read the reviewer's file yourself.
2. **Wait for its report** before you revise or finish.
3. If the report ends in `PASS`, that draft is final.
   Otherwise copy the draft with `cp drafts/NNNN-<slug>-pass1.html drafts/NNNN-<slug>-pass2.html`.
   Take each finding in turn and check it, checking a factual correction against its source and adding any new support to the research notes. Decide which to act on, and note why for any you reject.
   Then start the `lesson-writer` subagent to **revise** the copy. Its task message names the plan, the research notes and the copy, gives the objective and minutes, and lists the findings to act on, each with its section. It holds the budgets: an addition has to be paid for by condensing or removing something less important.
   **Wait for its report.** Do not add to the lesson yourself. If it reports a finding as not met within the budgets, keep that and record it.
4. **At most two reviews.** After a first report with findings, send `pass2` to a new run of the reviewer in the same way.
   After the second report, if anything needs changing, copy to `pass3` the same way, have the writer revise it, and finish. Do not start a third review.
   Re-check by yourself everything changed after the last review, by reading the final draft against the findings and the plan.
5. Copy the final draft into place, once: `cp drafts/NNNN-<slug>-passK.html lessons/NNNN-<slug>.html`. `lessons/` gets exactly one new file.
   If the copy is denied, write that file with Write instead.
6. Write `review-records/NNNN-lesson.md`: where you departed from the plan and why; the writer's table of planned and estimated words and minutes for each pass, with what paid for each addition and any budget not met; the number of reviews; for each of the four reviews, its findings with check number and section, and what you changed or why you did not; the verdict of each last review; and which changes no review saw.

If the reviewer cannot be started or returns no report, check the draft yourself and say so in the record.
The record and the reviewer's reports stay out of your message to the learner.

## Records

Learning records are evidence of learning, not a log of what was covered (`references/LEARNING-RECORD-FORMAT.md`).
Write one when the learner shows real understanding of something non-trivial, tells you what they already know, has a misconception corrected, or changes their mission.
`GLOSSARY.md`, once it exists, is the workspace's language: use its terms in every lesson, and add a term only when the learner uses it correctly (`references/GLOSSARY-FORMAT.md`).

## The guides

| File | Read it when |
|---|---|
| `references/LESSONS.md` | teaching: length, shape, design, figures, practice, sources |
| `references/lesson-template.html` | teaching: the starting point for every lesson |
| `references/MISSION-FORMAT.md` | writing or revising `MISSION.md` |
| `references/LEARNING-RECORD-FORMAT.md` | writing a learning record |
| `references/RESOURCES-FORMAT.md` | adding to `RESOURCES.md` |
| `references/GLOSSARY-FORMAT.md` | adding to `GLOSSARY.md` |

---

Adapted from the `teach` skill in mattpocock/skills (MIT License, copyright (c) 2026 Matt Pocock); the full notice is in `THIRD-PARTY.md` at the root of the template repo.
