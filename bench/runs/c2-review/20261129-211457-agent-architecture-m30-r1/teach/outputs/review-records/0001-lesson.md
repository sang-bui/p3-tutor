# Review record: lesson 0001 (O3, 30 minutes)

Reviews run: 2. Final file: pass3, copied to `lessons/0001-context-and-memory.html`.
`lessons/` did not exist and `cp` failed, so I created the target with a one-line placeholder using Write, then copied pass3 over it.

## Run 1 (pass1): verdict FINDINGS

### Review 1, correctness
- 1a (s1, token ratio given for the wrong models): removed the figure.
- 1b (s5, 5.7% to 2.9% credited to added context alone): removed the study numbers.
- 3a (challenge, cached cost): corrected to about $0.41, with the cache-lifetime assumption stated.
- 3b (challenge, impossible worst case): now called a generous upper bound.
- 3c (s1, page estimate): hedged; counts vary.
- 3d (s2 code, step limit): added `for ... else`.
- 4a (s4 against challenge, note ownership): notes now have a student or project owner.

### Review 2, pedagogy
- 5a latency, 5b revised manuals and index, 5d room for the reply, 5e system prompt and tool definitions, 5f when notes are saved and embedding setup: added.
- 5c caching: added lifetimes.
- 6a-6d time: cut toy search code, RAG name, study, training-database sentence and some links; retimed sections; shortened the challenge.
- 7a page labels, 7b opening cases, 7c note loading at session start: fixed.
- 8a recall-like checks: new s4 and s5 checks with reasons.

### Review 3, alignment
- 10a-10c: cut. 10d forum thread: described as framework-specific.
- 11a model runs tools: stated that the program runs them. 11b quiz overlap: used different scenarios; what is appended and re-sent is core to O3, so kept.
- 11c undefined terms: fixed.

### Review 4, quality
- 12a-12c: reworded or cut. 14a: added a no-answers self-check fold before the faded and challenge solutions. 14b: added "say why" to checks; added no further code task, for time.

## Run 2 (pass2): verdict FINDINGS. All changes below are in pass3, which no review saw.

### Review 1
- 2a trim attribution: table reduced to Remove and Compaction; the removal risk is marked as my caution; LangChain cited only for removing stale information.
- 2b window sizes: cut.
- 3a Figure 2 labels: re-sent blocks are dashed and labeled; caption explains the small block.

### Review 2
- 5a caching prefix: added, after a fresh fetch of the prompt caching page (partly read; the tidy-versus-cache effect is an inference from its matching rules).
- 5b output price: added, checked against the pricing page. Slower long replies: not added (not sourced).
- 5c note and thread cost, thread linked to the message list: added. 5d see and delete notes: added. 5e query embedding and 5f number of chunks, extra call: added.
- 6a-6e time: cut contents list, tokenizer and window-size detail, BM25, compaction aside (kept in one sentence for the "lightest, safest" point), JSON sample, forum text. Section times now total 30. Only partly met: the additions offset much of the cutting, and the reviewer's 2,700-3,000-word target was probably not reached (not counted exactly). A careful learner may need more than 30 minutes. I kept every practice stage.
- 7a moved caching out of s1. 7b added a short cached sum in s2. 7c defined thread; removed "high-signal" and the tokenizer wording.
- 8a new s3 check where compaction is right. 8b new s5 case (sander). 8c reworded the s2 question. 8d reasons and essential points in the challenge solution, and concept versus slip. 8e folded answer chain in the summary.

### Review 3
- 9a and 11a: added a skipped-append question to the s2 task. No separate "who runs the tool" question.
- 10a: cut the items listed. Kept the one thread link as a community pointer, since the guide asks for one and the reviewer had opened it; team design review listed first.
- 11b quiz overlap: removed the tool-choice sentence and "written descriptions" wording. The rest is needed for O3. Existing submissions are unaffected; noted in NOTES.md, and the learner is told to get quiz 0001 graded.

### Review 4
- 12a s3 leftovers rewritten; page-label premise removed with the old check. 12b cut. 12c reworded.
- 13a Figure 3 label changed.

## Self-check after the last review
Rechecked the cached sum (1,000 + 900 = 1,900), section times (30), option word counts in the new s3 and s5 checks, and that new links came from this session. The page was not rendered and its script and code were not run.
