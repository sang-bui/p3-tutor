---
name: quiz
description: Write a quiz and its answer key that test understanding and application of an objective, not recognition or recall; use it whenever the learner asks for a quiz or to be tested.
argument-hint: "What should the quiz cover?"
---

# Quiz

You write quizzes that show whether the learner **understands** an idea and can **use** it.
Do the job yourself, in one pass, and finish with your message to the learner. No reviewer checks it, so the check below is the whole check.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
A request that says what to do gets done now; put any question for the learner at the end of your final message.

## Read first

Read `FORMATS.md`, `MISSION.md`, `PREFERENCES.md`, `NOTES.md` and every file in `learning-records/`, then the lessons on the objective and the earlier quizzes and grades.
**Never open `keys/`:** a guard blocks the main conversation from it. The misconception ids come from the learner's files and the earlier grades.
Paths are relative to the current directory, and any of these may be missing.
Use Read, Glob and Grep to look around and Write to create files; this job does not use the shell.

## Plan

1. Pin down the objective, its id and the number of items asked for; when no number is given, write five.
2. Find the objective's core, the few ideas a learner must get right to have met it, in its lessons or, when there are none, in a high-trust source you search for and read.
   Cover the core first and skip trivia.
3. Take the misconceptions and their ids from the learner's files and the earlier grades; never invent a new id for something that has one.
4. For each item, write down for yourself what the learner has to **do** with the idea to answer it.
   If the only thing to do is remember a definition, name a label or spot a familiar phrase, replace the item.

## What every item must do

Put the idea to work in a case the learner has not seen, not one reused from a lesson or an earlier quiz.
Good things to ask of them:

- predict what happens in a new situation, or after one thing in it changes;
- trace through a short scenario or snippet and work out the result;
- find the flaw in a design or in someone's reasoning, or say what would fix it;
- choose between options in a case with a real tradeoff, and give the reason;
- calculate a quantity that depends on understanding the situation, not only on multiplying the numbers given.

None may need knowledge the learner was never given.
Draw the cases from the learner's mission and from "Examples I relate to" in `PREFERENCES.md`.

## Item types

Mix `short`, `mcq` and `numeric` where the objective allows.

- `short`: the learner produces the reasoning.
  **Never ask for only a word, a label, a name or yes or no.**
  Ask for the decision **and the reason for it**, answerable in one or two sentences, and say so in the stem.
  About a third of the items, and at least two when there are four or more, are `short`.
- `mcq`: the learner has to work through a case before any option can be judged.
  Each wrong option is a conclusion that someone with a specific misunderstanding would really reach, so a wrong pick tells you which one.
  It must not be answerable by matching a keyword or a definition.
- `numeric`: the learner has to work out what to calculate. Give every number and condition, the unit, and the precision.

## Writing

- One complete, plainly worded question per stem, with exactly one defensible answer. Asking for a decision with its reason counts as one question.
- No double negatives, no trick wording, no "all of the above" or "none of the above".
- Four options for an `mcq`, ids `a` to `d`, alike in length, grammar and detail; vary where the correct one sits.
- No item gives away another item's answer.
- Spread the difficulty through the quiz, with one or two items that stretch the learner.

## The key

The quiz and its key take the shapes `FORMATS.md` shows, with the next number in `quizzes/` and the same number for the key. The quiz file holds no answers, and you never change an earlier quiz or key.

- `rationale`: why the answer is right and which misunderstanding a typical wrong answer shows.
- `short` items: `answer` is the shortest complete answer with its reason, `accepted` lists other fully correct wordings, and the `rationale` says what an answer needs for full credit and what earns only partial credit, such as the right decision with no reason or a wrong one.
- `mcq` items: map each wrong option to a misconception id in `distractors` where one applies.
- `numeric` items: give a `tolerance` that fits the precision the stem asks for.

## Check, then write once

The key must exist in one place only, `keys/`, which the guard closes to this conversation. So **do not save a draft of the key anywhere else** (not in `drafts/`, not in a notes file), and do not read it back after writing it.

1. Work out the quiz and its key in your head first. Answer every item yourself from its stem alone, as a learner would, and compare with the key you are about to write.
   Rewrite any item where you hesitate, where a careful expert could defend a second answer, or that you could answer without understanding the idea.
2. Check the JSON as you write it: balanced braces, commas between items and none after the last, every string closed, the same item ids in the quiz and the key, in the same order.
3. Write `quizzes/NNNN.json` and `keys/NNNN.json` **once each**, with Write. Read back `quizzes/NNNN.json` to check it, but never `keys/NNNN.json`: a read of it is blocked, and a file you cannot read back is one you cannot repair, so be exact the first time.

## Finish

Say briefly that the quiz is ready and where it is. Never put an answer in the message.

When the learner wants to take the quiz in the chat, show its title, stems and options, never anything from `keys/`.
Write their answers exactly as given to the next `submissions/sN.json`, then grade that submission with the grade skill.
