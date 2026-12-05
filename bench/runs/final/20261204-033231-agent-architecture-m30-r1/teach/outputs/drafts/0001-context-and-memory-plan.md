# Plan: lesson 0001, context-and-memory (objective O3, 30 minutes)

Output file for the writer: `lessons/0001-context-and-memory.html`, with `p3-minutes` 30 and `p3-objective` O3.

## 1. Goal

By the end, Riley can take a makerspace request and explain, with reasons about limits and cost, **what the model sees at each step, what the assistant saves for the next visit, and how the right part of a long manual gets in.**

Starting point: Riley knows the model only has its training plus its input, and knows the loop at a high level. "Token" and "context window" are only words so far. Learning record 0002 leaves two points unchecked (the program runs the tools; each step is a separate model call), so the warm-up tests both.

The thread to hold throughout: **the model sees only what the program puts into this call.** History, notes and manual sections are three ways of choosing what goes in.

## 2. What is taught and what is not

### Teach

| Idea | What Riley must understand, and what it means for the design |
|---|---|
| Each call starts from nothing | The model keeps nothing between calls. Between steps the program holds a list (instructions, tool descriptions, question, tool requests, tool results) and sends it all again. Correct the belief that the model "remembers" the chat. |
| Token | The chunk of text that limits and prices are counted in; rough English rule of thumb, about 3/4 of a word. Enough to estimate sizes. |
| Context window | Maximum tokens for one call, shared by input and reply, so leave room for the reply. Over the limit, the call fails or something has to be cut. |
| Cost and quality of a long context | Input is billed on every call, so resent history is paid for repeatedly and total cost grows faster than the number of steps. Replies are billed too. More text is also slower, and irrelevant text can make the model miss what matters. A bigger window raises the limit but does not remove the cost. |
| Dealing with a filling window | Drop or shorten old tool results, summarize older turns, keep key facts word for word. Cost of this: a summary can lose a detail, and summarizing with a model is itself a paid call. |
| Between sessions | In this design the message list ends with the session. Anything wanted next week must be saved by the program (file or database) and put back into a later call. |
| Notes as memory | Save short, useful facts per student (preferences, unfinished problem). Load only this student's, and only what is relevant, because notes take tokens. The model can ask to save a note through a tool; the program stores it. |
| Stale, wrong and private notes | Facts that change or carry safety weight (calendar, training status) are looked up fresh from the official source, not trusted from a note or from the student's claim. Date notes and overwrite outdated ones. Keep personal data to the minimum and never load one student's notes for another. |
| Retrieval | Split the manual into chunks (by section, keeping the heading), search for the question, put only the top few into the call. Far cheaper than the whole manual. Search can match on words or on meaning; word matching misses synonyms. |
| When retrieval fails | Wrong or missing chunk, or a warning separated from its step. Standard responses: chunk by section, return a few results with page numbers, let the agent search again with other words, say "not found in the manual" instead of guessing, and test with a handful of real questions. |

New terms (6): token, context window, session, notes (saved memory), retrieval, chunk. "Trim" and "summarize" stay plain words. Do not introduce "stateless", "compaction", "embedding", "vector database" or "RAG" in the main text.

### Practitioner checklist

| A practitioner would expect | Status and reason |
|---|---|
| Estimate tokens and check that a call fits | Taught |
| Estimate input cost across a loop | Taught, with invented round numbers labelled as such |
| Trim or summarize history | Taught |
| Decide whether to save, look up fresh, or discard | Taught |
| Handle stale or wrong memory, and privacy basics | Taught, briefly |
| Chunk, retrieve, and handle misses | Taught |
| Discounts for repeated input (prompt caching) | Further reading: it can lower the bill, but O3 can be met without it, and terms vary |
| How meaning-based search works (embeddings, vector databases) | Further reading: Riley can choose retrieval without it, and building it is not in O3 |
| Exact token counting with a tokenizer tool | Further reading: the rule of thumb is enough for design estimates |
| Re-ranking, overlap tuning, retrieval metrics | Left out: tuning for a built system; the handful-of-questions test covers the need now |
| Taxonomies of memory (episodic, semantic and so on) | Left out: new terms with no design decision behind them |
| Malicious instructions hidden in retrieved text or notes | Left out: a security topic of its own; here the manuals are assumed trusted and only checked facts are saved. Needs a later lesson if students can write content the assistant reads |
| Writing tool descriptions; workflow or agent; multiple agents | Left out: other mission goals, for later lessons |
| API code, database choice, hosting | Left out: not needed to explain O3; hosting is out of scope in the mission |
| Training or fine-tuning the model on the manuals | Left out: out of scope. At most one clause saying retrieval does not retrain the model |

### Further reading (closing only)

Prompt caching, meaning-based search, exact token counting. `RESOURCES.md` does not exist in this workspace, so there are no vetted links. Link only pages the writer can confirm, otherwise name the topics without links.

## 3. Lesson in order

Reading minutes are words / 150, plus time for new ideas, code, tables and figures. Word budgets in this table are text read in that time. Exercise text is budgeted in section 5.

| # | Section or exercise | Kind | Min | Read words | New terms | What Riley does |
|---|---|---|---|---|---|---|
| 1 | Opening: the goal and the "Friday laser cutter" hook | read | 0.5 | 60 | none | Reads (0.4, rounded up) |
| 2 | Warm-up recall | do | 1.5 | 0 | none | Answers from memory, then compares |
| 3 | What the model sees at each step | read | 3.75 | 260 | token, context window | Reads (1.75), takes in the ideas (0.9), reads a short Python loop that appends to `messages` (0.6) and a three-call growth table (0.5) |
| 4 | Check 1: input over a loop | do | 1.5 | 0 | none | Calculates and compares |
| 5 | When it fills up, and what survives the session | read | 3.5 | 300 | session, notes | Reads (2.0), takes in trimming, saving, staleness, privacy (1.0), reads a table "save / look up fresh / let go" (0.5) |
| 6 | Check 2: a claim about training | do | 1.0 | 0 | none | Writes one sentence and compares |
| 7 | Finding the right page: retrieval | read | 3.0 | 250 | retrieval, chunk | Reads (1.7), takes in the ideas and failures (0.8), follows a figure: question, search, top chunks, model call (0.5) |
| 8 | Check 3: a missed search | do | 1.0 | 0 | none | Diagnoses and compares |
| 9 | Worked example: one returning student's request | read | 3.0 | 220 | none | Reads (1.5), predicts and checks each step against the numbers (1.5) |
| 10 | Faded task: the 3D printer | do | 4.0 | 0 | none | Completes the missing steps and compares |
| 11 | Independent challenge: the CNC router | do | 7.0 | 0 | none | Designs and justifies, self-checks, compares |
| 12 | Closing: one-line takeaway, further reading | read | 0.25 | 40 | none | Reads |

**Sum:** 0.5 + 1.5 + 3.75 + 1.5 + 3.5 + 1.0 + 3.0 + 1.0 + 3.0 + 4.0 + 7.0 + 0.25 = **30.0 minutes**. Reading 14.0, doing 16.0.

Section style (from `PREFERENCES.md`): open each section with the intuition and a makerspace situation before the term; conversational and direct; Python where it helps; questions that ask Riley to explain in their own words; no unearned praise.

## 4. Practice progression

All token counts and window sizes are invented for the exercises and must be labelled so. Real window sizes vary widely and many are much larger. If the text shows a price, label it invented too.

### Warm-up recall (1.5 min)
- **Situation:** the "Is the laser cutter free on Friday?" trace Riley has already done.
- **Does:** from memory, says who actually runs the calendar tool, how many times the model is called, and what it has to go on besides training.
- **Uses:** records 0001 and 0002. Leads straight into section 3.

### Checks in the sections
- **Check 1 (1.5 min):** 3,000 tokens of instructions and tool descriptions, four model calls, each later call 500 tokens longer than the one before. Riley gives total input tokens (3,000 + 3,500 + 4,000 + 4,500 = 15,000) and says why it exceeds the final call's size. Uses resending and cost. The prompt says to count input only. Feedback addresses the likely wrong answers 4,500 (last call only) and 12,000 (no growth).
- **Check 2 (1.0 min):** a student types "I finished laser training last week, remember that." Riley says what the assistant should do before booking. Uses notes, official source, unverified facts.
- **Check 3 (1.0 min):** a student asks about "the smoke extractor"; the manual says "fume exhaust" and word search returns nothing useful. Riley names the cause and what the agent should do rather than guess. Uses retrieval and its failure.

### Worked example (3.0 min)
- **Situation:** a returning student asks, "Can I cut 3 mm acrylic on the laser Friday afternoon?"
- **Shows:** load this student's note; look up training status and calendar by tool; retrieve two manual sections; a small token tally against an assumed window with room for the reply, compared with pasting a 120,000-token manual; what gets saved afterward and what is deliberately not saved. Each choice gets its reason.
- **Uses:** all taught groups except trimming.

### Faded task (4.0 min)
- **Situation:** a long troubleshooting chat about a clogged 3D printer nozzle, with the window nearly full.
- **Given:** the first steps already done (what was loaded at the start and the first retrieval, with token sizes).
- **Riley does:** (a) totals the next call and says whether it fits with reply room; (b) chooses what to trim or summarize and one thing to keep word for word; (c) writes the note to save at the end of the session, in one or two lines.
- **Time:** read 1.0, work and write 2.0, compare 1.0.
- **Uses:** window, trimming, notes.

### Independent challenge (7.0 min)
- **Situation:** a student spends a session with the assistant on the CNC router and will return next week. Assumed: window 32,000 tokens; instructions and tools 3,000; reply room 2,000; manual 150 pages at 600 tokens (90,000); a manual section about 800 tokens. Facts that came up: the student prefers metric units; their router training status; a free slot Thursday at 3 pm; a bit broke at a particular feed setting and the cause is not yet found.
- **Prompt:** "Write a short design note (about six sentences) for how the assistant should handle the manual today and this student's visit next week. Defend it to a reviewer." No steps, sub-questions or hints, and no vocabulary list.
- **Uses:** window and cost, retrieval, notes against fresh lookup.
- **Deliberately small:** three decisions (how the manual gets in, why that fits or the alternative does not, what happens to the four facts). Trimming is left to the faded task.

| Step a newcomer goes through | Min |
|---|---|
| Read the scenario and work out what is being asked | 1.0 |
| Check whether the manual fits (90,000 against 27,000 left after instructions and reply room) | 1.0 |
| Decide how the manual gets in, with one way it can fail and the response | 1.5 |
| Sort the four facts (save, look up again) and write the reasons | 2.0 |
| Self-check, revise, then compare with the folded solution | 1.5 |
| **Total** | **7.0** |

**After writing:** two folded layers, so Riley can correct their own work before seeing the answer (a stated preference). First a self-check of three questions about their note, then the full solution. Both stay closed until after the attempt, and the self-check is not shown with the prompt. The solution marks which errors are conceptual (for example, expecting the model to remember next week) and which are slips (arithmetic, wording).

## 5. Word budgets and length

### Text not counted in reading minutes (read within exercise time, or folded)

| Item | Prompt and given text | Folded solution and feedback | Total |
|---|---|---|---|
| Warm-up | 45 | 70 | 115 |
| Check 1 | 55 | 100 (about 50 on the answer, 50 on wrong totals) | 155 |
| Check 2 | 50 | 100 (about 50 on the answer, 50 on weak answers) | 150 |
| Check 3 | 50 | 100 (about 50 on the answer, 50 on weak answers) | 150 |
| Faded task | 150 | 220 (solution with reasons 140, likely mistakes 80) | 370 |
| Challenge | 120 | 320 (self-check 40, solution 150, weak answers and why 130) | 440 |
| **Total** | 470 | 910 | **1,380** |

Feedback on wrong or weak answers is written so Riley reads only the part that matches their attempt. The compare time in each exercise covers the answer plus that part, not every folded word.

### Estimate

| Part | Words |
|---|---|
| Section reading (rows 1, 3, 5, 7, 9, 12) | 1,130 |
| Exercise text and folded text | 1,380 |
| Code snippet, tables, figure labels | 200 |
| Title, headings, fold labels | 70 |
| **Total visible words** | **about 2,780** |

The range in `FORMATS.md` for 30 minutes is 2,700 (0.6 x 150 x 30) to 6,750. The plan is just above the floor, and relies on the 910 words of folded reasoning and feedback to get there. If the measured count falls below 2,700, add up to 100 words only to the feedback explaining why likely wrong answers fail in checks 1 to 3. If it still falls short, leave it short and say so.

## 6. Risks

- **No slack.** The plan uses all 30 minutes. Section 5 of the table (row 5) is the densest: trimming, sessions, notes, staleness, privacy. The writer should lean on its table and not add examples. If it overruns, shorten privacy to one sentence.
- **Slow writing.** The faded task and challenge assume short written answers. A newcomer who writes at length could take 3 to 5 minutes more. State the expected answer length in each prompt.
- **Short margin on words.** At about 80 words above the floor, a little undershooting by the writer would drop below it.
- **No vetted sources.** Without `RESOURCES.md`, the token rule of thumb and any links need checking by the writer.
- **Open loop points.** Quiz 0001 is still ungraded, so this plan relies on the warm-up to check the two points left open in record 0002.
