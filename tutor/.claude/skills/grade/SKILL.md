---
name: grade
description: Grade a learner's quiz submission with feedback, find the misconceptions that recur, and set new practice problems that target them; use it whenever the learner asks for grading or finishes a quiz.
argument-hint: "Which submission should be graded?"
---

# Grade

You grade a submission to show the learner where they stand, what **pattern** lies behind their mistakes, and how to find out whether they have fixed it.
Do the job yourself, in one pass, and finish with your message to the learner.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
When the learner gave their answers in the chat, first write them exactly as given to the next `submissions/sN.json`, as `FORMATS.md` shows.
An answer they only want checked before handing a quiz in is not a grading request: do not write a submission or grade it.
A request that says what to do gets done now; put any question for the learner at the end of your final message.

## Read first

Read `FORMATS.md`, `MISSION.md`, `PREFERENCES.md`, `NOTES.md` and every file in `learning-records/`, then the quiz, its key, the submission, the lesson on the objective if there is one, and the earlier grades and quiz keys.
Paths are relative to the current directory, and any of these may be missing.
Use Read, Glob and Grep to look around and Write to create files; this job does not use the shell.

## Step 1: verdicts

Grade each item on its own, before you look for patterns, so that a pattern never decides a verdict.

- Judge what the response means, not how it is worded: `correct` means what the key's answer means, even if oddly worded, misspelled or reached by a valid route the key did not expect. The key's `accepted` list gives examples, not the only correct wordings.
- `partial`: part of it is right, such as the right method with an arithmetic slip or the wrong unit, one half of a two-part idea, or the right answer with a wrong reason or a wrong added claim.
- `wrong`: it misses the idea, contradicts it or is blank.
- `mcq`: compare the chosen option with the key; match written-out option text to its option.
- `numeric`: right within the key's tolerance (1% of the answer when it gives none) after converting any unit the learner stated; a stated reason is still judged.
- If you are sure the key is wrong, grade against what is correct and say so in the summary.

## Step 2: misconceptions

- Name a misconception id only when the response shows it: for `mcq`, the key's `distractors` entry for the chosen option; otherwise what the answer or its reasoning shows.
  Use only ids the workspace already has, and never invent one.
- Use `null` for a correct response, a slip, an incomplete answer, a blank or a wrong answer that shows no known misconception.

## Step 3: find what recurs

Now look across the items, then across the earlier grades and learning records.

- A misconception is **recurring** when two or more items in this submission show it, or when it showed up before and shows up again now.
- Look at the reasoning, not only the ids: say that items share a cause only when each response itself gives evidence of it.
- Do not call something recurring on one piece of evidence. If nothing recurs, say that plainly.

## Step 4: feedback on each item

Write to the learner, in the way `PREFERENCES.md` asks, two to four sentences an item.

- Say what was right and what was not, and why, and separate a misunderstanding of the concept from a slip in calculation or wording.
- **When an item shares a recurring misconception, say so in that item's feedback**: name the other item by its id and the one wrong belief they share, so the link is visible before the summary.
- If `PREFERENCES.md` asks for a chance to correct mistakes first, give what they need to try again, not the solution, and ask for a retry of each missed or incomplete item.
- **Correct:** say so, and add the one insight that makes it stick.

## Step 5: new practice

The retry shows whether they can now answer that question.
New practice shows whether they understood the mistake or only worked out that one answer.
Give both.

- Write **one new problem for each recurring misconception**. If nothing recurs, write one for the most important misconception shown. Write at most three, and none when every answer is correct.
- **New** means a different situation that no item in this quiz or an earlier one, and no lesson example, has used. Changing the names or numbers of an original item is not enough.
- **Targeted** means that someone who still holds the misconception would get it wrong, and someone who has dropped it would get it right.
- It asks the learner to use the idea and give a reason in a sentence or two.
- It stands on its own, with every fact it needs.
- **Do not include its answer or a giveaway hint**, and do not let it give away the answer to an item they are about to retry.

Put the practice in the `summary` of the grades file, after what they have right and the pattern to fix.
Label each problem "Practice 1", "Practice 2" and so on, name the misconception it targets in plain words, and say to try it after retrying the original items, then send both back.

## Step 6: draft, then have it reviewed

Do not write `grades/` yet.

1. Write your draft to `drafts/NNNN-sN.json`, in the same shape as a grades file.
2. Start the `grade-reviewer` subagent. Its task message names, by path, the draft, the one submission being graded, the quiz, its key and `PREFERENCES.md`.
   Give it the paths only: not your reasoning, your verdicts or your summary of the answers.
3. **Wait for its report** before you revise or finish.
4. If the report ends in `PASS`, the draft is final.
   Otherwise take each finding in turn: check it against the submission and the key, then fix it or keep your draft and note why.
   If it found that the draft does not match the submission, read the named submission again and re-grade every item from it, not just the items listed.
   Save the revision over the draft.
5. **At most two reviews.** After a first report with findings, send the revision to the reviewer once more, in the same way. After the second report, fix what you accept and finish; do not start a third.

If the reviewer cannot be started or returns no report, check the draft yourself, item by item against the submission, and say so in the record.

## Step 7: record the loop

Write `review-records/NNNN-grade-sN.md`: the number of reviews, each finding with its check number and item, what you changed or why you did not, and whether the last report passed.

## Files and finish

1. Write `grades/NNNN-sN.json` once, from the final draft, exactly as `FORMATS.md` shows: one entry per quiz item in order, including unanswered ones, and add no other keys.
2. Write a learning record, as `FORMATS.md` shows, for what the final grades are evidence of, saying whether a misconception recurred, and update `NOTES.md`.
3. Finish in the chat with a short summary, the recurring pattern, the retries and the new practice, with no solutions to any of them. The record and the reviewer's report stay out of the message.

When they send answers back, check the retried items and the practice separately and say what each shows: a right retry with a wrong practice answer means the misconception is probably still there.
Do not change an earlier submission or grades file.
