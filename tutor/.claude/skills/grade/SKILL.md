---
name: grade
description: Grade a learner's quiz submission through the grader subagent, with feedback, the misconceptions that recur and new practice problems; also check the retries and practice answers sent back afterward; use it whenever the learner asks for grading or finishes a quiz.
argument-hint: "Which submission should be graded?"
---

# Grade

You get a submission graded and tell the learner where they stand, what **pattern** lies behind their mistakes, and how to find out whether they have fixed it.
**You never open `keys/`.** A guard blocks the main conversation from it, and the `grader` subagent does the grading from the key. You start the grader and the reviewer, wait for each report, and pass on only what grading and feedback need.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
A request that says what to do gets done now; put any question for the learner at the end of your final message.
Retries and practice answers sent back after a grading are a **recheck**: go to the last section.
An answer they only want checked before handing a quiz in is not a grading request: do not write a submission or grade it.

## Step 1: pin down the one submission

Grading is of **one** submission, and everything below is about that one file.
- If the request names a file, such as `submissions/s2.json`, that is the submission.
- When the learner gave their answers in the chat, write them exactly as given to the next `submissions/sN.json`, as `FORMATS.md` shows. That file is the submission.
- Never open another file in `submissions/`. An earlier attempt may be ungraded; it is not this submission's history. Earlier files in `grades/` and the learning records are the history.

Read `FORMATS.md` and the quiz (never its key), so you can see what was asked. `NNNN` below is the quiz's number and `sN` the submission's.

## Step 2: have it graded

Start the `grader` subagent to **grade**. Its task message names, by path, the quiz, its key (`keys/NNNN.json`: pass the path, never open it), the one submission, and the draft to write, `drafts/NNNN-sN-pass1.json`.
**Wait for its report.** The report holds the path and each item's verdict and misconception id, and nothing from the key.
If a report says anything that looks like the key's answers, such as which option is right, do not use it and do not repeat it.
If the grader reports that it could not grade, or that the submission was not the one named, stop and tell the learner.

## Step 3: have the draft reviewed

Start the `grade-reviewer` subagent. Its task message names, by path, the draft, the one submission, the quiz, its key and `PREFERENCES.md`. Give it nothing else: not your reasoning, the verdicts or a summary of the answers.
**Wait for its report.** Its findings are about the draft and the submission, and carry no key text.

## Step 4: revise, at most twice

- If the report ends in `PASS`, the draft is final.
- Otherwise copy the draft with `cp drafts/NNNN-sN-pass1.json drafts/NNNN-sN-pass2.json`, then start the `grader` to **revise** the copy. Its task message names the copy, the quiz, the key path and the submission, and lists the findings to act on, each with its item. Wait for its report.
- **At most two reviews.** After a first report with findings, send the revised copy to a new `grade-reviewer` once more, the same way. After the second report, if anything needs changing, copy to `pass3`, have the grader revise it, and finish. Do not start a third review.
- If the reviewer finds that the draft does not match the submission, have the grader re-grade every item from the named submission.

If the grader or the reviewer cannot be started or returns no report, say so in the record.

## Step 5: put the grades in place and record the loop

1. Copy the final draft once: `cp drafts/NNNN-sN-passK.json grades/NNNN-sN.json`. If the copy is denied, write that file with Write from the draft. `grades/` gets exactly one new file.
2. Write `review-records/NNNN-grade-sN.md`: the number of reviews, each finding with its check number and item, what changed or why not, and whether the last report passed.
3. Write a learning record, as `FORMATS.md` shows, for what the grades are evidence of, saying whether a misconception recurred, and update `NOTES.md`. Draw only on the grades file and the learner's own answers, and state no corrected answer to a missed item.
4. Finish in the chat. **The finished grades file is the only source for what you tell the learner.** You may format it for reading, such as a table of verdicts, but say only what is in it: its verdicts, its feedback, its summary, its retries and its practice, in the grader's own wording. Do not add an explanation, a hint, a solution or an interpretation of your own, not even a true one, and do not restate a corrected idea that the feedback held back. What the grader left for the learner to work out stays for them. If the grades file leaves something unclear, say so and ask the grader to revise it; do not fill the gap yourself. The record and the reports stay out of the message.

## Recheck: retries and practice answers sent back

Start the `grader` to **recheck**, with the grades file, the learner's retries and practice answer exactly as given, and the key path. It writes no file. Wait for its report, then tell the learner what each retry and the practice show, in the grader's wording and adding nothing of your own: a right retry with a wrong practice answer means the misconception is probably still there.
Do not change an earlier submission or grades file.
