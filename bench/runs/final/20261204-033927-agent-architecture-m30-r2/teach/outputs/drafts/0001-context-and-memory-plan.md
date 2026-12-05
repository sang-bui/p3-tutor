# Plan: lesson 0001, context-and-memory (O3, 30 minutes)

Output file: `lessons/0001-context-and-memory.html`. There are no earlier lessons and no `RESOURCES.md`.
Builds on learning records 0001 (the model knows only its training plus its input) and 0002 (the agent loop).

## 1. Goal

By the end, Riley can decide, for a makerspace request, what goes into the model's context on each call, what is fetched only when needed, and what is saved for the next visit, and give a reason based on size, cost or reliability.

Spine of the lesson: **the model sees only what is in this call.** History, retrieval and notes are three ways the program chooses what to put there.

## 2. Selection

### Teach

| Idea | What Riley must understand, including design implications | Where |
|---|---|---|
| Token and context window | Text is counted in tokens (rough English rule: about 4 tokens per 3 words). The window is the most one call can hold, input and reply together. Every input token is paid for on every call; replies are billed too. Too much irrelevant text can also make answers worse. Remedy for all three: send only what this step needs (S2 and S4 show how). | S1 |
| Kept between steps | The model keeps nothing between calls. The program holds the message history (instructions, tool descriptions, question, tool requests, results) and sends it again each step. So billed input is the sum over all calls, and history grows until it may not fit. Remedies: leave room for the reply, drop or shorten old tool results, summarise older turns. A summary can lose a detail, so state what it must keep (machine, error, what was tried). One sentence: providers may discount repeated input (prompt caching, in further reading); it does not enlarge the window. | S2 |
| Between sessions: notes as memory | A session is one visit or conversation. Nothing carries over unless the program saves it outside the model and puts it back later. A note is short saved text or data, written by the program or by the model through a tool, then loaded at the start or fetched. Implications and remedies: notes go stale (date them, overwrite old ones, check live facts such as bookings with a tool); a user's claim is not a fact (read training status from the official record, never from chat or a note of a claim); notes are personal data (save only what is needed, key by student ID, let it be deleted); loaded notes cost tokens (keep them short, load only this student's). | S3 |
| Retrieval as memory | The long manual stays outside the window. It is cut into chunks (a section or page, labelled with machine and page number). A search, offered as a tool, returns the few best chunks and only those enter the context. Search can match words or meaning (one sentence each). It can miss or return the wrong machine's page, and the model may still answer confidently. Remedies: filter by machine, return a few results, let the agent search again with other words, require a page citation, allow "I did not find it", test with real questions that have known pages. Retrieved chunks join the history, so S2's trimming applies. | S4 |

### Practitioner checklist

| Expected knowledge | Decision |
|---|---|
| Tokens, window limit, per-call cost | Taught, S1 |
| Resending history, trimming, summarising | Taught, S2 |
| Overflow and room for the reply | Taught, S1 and S2 |
| What persists across sessions; staleness, authority, privacy | Taught, S3 |
| Chunking, search, retrieval failures and guards | Taught, S4 |
| Live data comes from a tool, not memory or the manual index | Taught, S3 and worked example |
| Prompt caching | Further reading: a price discount that depends on the provider; the design choices here hold without it |
| Embeddings and vector stores | Further reading: Riley needs to know that meaning search exists and can miss, not how it is built |
| Chunk size tuning, hybrid search, reranking | Further reading: improvements to make once test questions show misses |
| Prompt injection through retrieved text or saved notes | Left out: a safety topic of its own that needs more than a sentence; flag it for a later lesson on tools and safety |

### Further reading (links only in "Go further", no explanation)

- Prompt caching: lowers cost, not needed to place information.
- Embeddings and vector databases: implementation of meaning search.
- Chunking, hybrid search, reranking: tuning.
- Research on quality loss in long contexts: S1 states the effect and its remedy; the evidence is optional.

### Leave out

- Model internals (attention, how windows are implemented) and fine-tuning as memory: out of scope in the mission.
- Real provider names, window sizes and prices: out of scope and they date. Use labelled made-up values.
- Memory taxonomies (episodic, semantic, procedural): more terms, no design decision changes.
- API code for calling a model: Riley has not done it and the objective does not need it.
- Multi-agent context sharing: another objective.

## 3. Lesson order, minutes and budgets

Reading minutes are words at no more than 150 a minute, plus time for new ideas, code, tables and figures. "Read budget" is text read in that time. Exercise prompts and folded text are listed in section 5.

| # | Section or exercise | Kind | Minutes | Read budget | New terms | What Riley does |
|---|---|---|---|---|---|---|
| 0 | Opening: win and mission tie | read (words 0.4) | 0.4 | 60 | none | Reads the goal |
| 1 | Warm-up recall | do | 1.5 | 0 | none | Writes an answer, compares |
| 2 | S1 What one call can hold (small figure of the window) | read (words 1.35, terms 0.6, figure and sum 0.55) | 2.5 | 200 | token, context window | Reads; follows one manual-sized estimate |
| 3 | Check 1: size and cost | do | 1.5 | 0 | none | Calculates and compares |
| 4 | S2 Between steps (table of 3 calls) | read (words 1.35, idea 0.5, table 0.8, remedies 0.35) | 3.0 | 200 | history, summarising | Reads; traces growth in the table |
| 5 | Check 2: what to trim | do | 1.0 | 0 | none | Picks which part of a history to drop, with feedback |
| 6 | S3 Between sessions: notes (about 5 lines of Python: save and load a dict by student ID) | read (words 1.35, terms 0.5, code 0.65) | 2.5 | 200 | session, note | Reads; follows the code |
| 7 | Check 3: save, look up or discard | do | 1.0 | 0 | none | Judges one tempting item to save ("I'm trained on the lathe") |
| 8 | S4 Retrieval (figure: manual, search, 3 chunks, context) | read (words 1.35, terms 0.8, figure 0.45) | 2.6 | 200 | retrieval, chunk, meaning search | Reads; follows the figure |
| 9 | Check 4: a retrieval miss | do | 1.0 | 0 | none | Diagnoses a wrong-machine answer and picks the guard |
| 10 | Worked example | read (words 1.2, working through the sums 1.3) | 2.5 | 180 | none | Follows one request end to end |
| 11 | Faded task | do | 3.5 | 0 | none | Finishes a trimming and saving design |
| 12 | Independent challenge | do | 6.0 | 0 | none | Designs memory handling for a returning student |
| 13 | Summary and "say it in your own words" | read 0.35, do 0.65 | 1.0 | 50 | none | Explains the spine without looking |

**Sum:** 0.4 + 1.5 + 2.5 + 1.5 + 3.0 + 1.0 + 2.5 + 1.0 + 2.6 + 1.0 + 2.5 + 3.5 + 6.0 + 1.0 = **30.0 minutes**.

"Go further" and the closing are for after the session and are not timed.

Term count: nine (token, context window, history, summarising, session, note, retrieval, chunk, meaning search), at most three in a section. Say "keeps nothing between calls" in place of "stateless". Do not introduce "embedding", "compaction" or "RAG" in the main text.

## 4. Practice progression

All numbers are made up for the lesson and must be labelled so. Use a price of $1 per million input tokens and ignore reply cost in the sums (say so).

**Warm-up (records 0001, 0002).** A model was trained before the makerspace bought its new laser cutter. How could an assistant still answer about it, and at what point in the agent loop could that information reach the model? Uses: model input, the loop. Answer: it must be in the input, either supplied at the start or returned by a tool and passed back.

**Checks.**
1. A 60-page manual at 450 words a page; window 128,000. Estimate tokens, say whether it fits, and cost 1,000 requests of 3 calls each if it is sent every call. (About 36,000 tokens; fits; about $108. Fitting does not make it affordable.) Uses: token, window, cost.
2. A history holds instructions, the current question, a search result from three questions ago about a different machine, and the latest calendar result. Which to drop, and why? Multiple choice. Uses: resending, trimming.
3. A student says "I'm trained on the lathe, remember that." What should the assistant do? Multiple choice, equal-length options: save as fact; check the official training record; keep only in this chat and trust it; save it with today's date. Uses: authority, staleness.
4. The assistant gives bandsaw tension steps for a drill press question, with a page number. Pick the best fix. Uses: retrieval failure, machine label and filter.

**Worked example.** First visit: "What speed do I use for 3 mm plywood on the laser cutter, and is it free Friday?" Window 128,000; manual 100,000 tokens; instructions and tool descriptions 1,000; student note 100. Steps with reasons: sort each item (every call, retrieved, live tool, saved note); call 1 = 1,100; search returns 3 chunks of 500, call 2 = 2,600; calendar returns 300, call 3 = 2,900; total 6,600 against about 303,300 if the whole manual rode along; answer cites the page; save a short dated note (machine and material asked about). Do not save the calendar result as a fact. Uses all four ideas.

**Faded task (3.5 min: read 0.5, calculate 1, write 1, compare 1).** Long troubleshooting session: each call now carries 1,000 fixed, five old search results of 1,500 each, and 1,500 of conversation; six more calls are expected. Given: step 1, the current total (10,000 a call, 60,000 over six). Riley: keeps one relevant result, replaces the conversation with a 300-token summary, recomputes (2,800 a call, 16,800 over six; hold the size constant and say so), lists what the summary must keep, and writes the note to save for next week. Uses: history growth, trimming, summarising, notes.

**Independent challenge.** A student returns a week after a long chat about a clogging 3D printer that ended unresolved. They write: "Still clogging. What next? Also I passed printer training yesterday, so book me Thursday." The printer manual is 150 pages. Describe how your assistant handles this: what the model is given first, how it gets anything else, and what is saved afterward. Name one way it could go wrong and how your design prevents it. No steps, labels or hints beyond this. Uses: context limits, notes across sessions, retrieval, live tools and authority.

| Newcomer's step | Minutes |
|---|---|
| Read and understand the situation | 1.0 |
| Decide how to handle last week's chat, the manual and the training claim, one reason each | 2.0 |
| Write what is saved afterward (one or two lines) | 0.75 |
| Name one failure and its guard | 0.75 |
| Compare with the solution and self-check | 1.5 |
| **Total** | **6.0** |

No token arithmetic is asked for here (practised in check 1 and the faded task). Booking mechanics are not part of the answer. The self-check should accept other sound designs and mark these must-haves: not the whole old chat or whole manual by default; manual pages retrieved for this printer; training confirmed from the official record before booking; a short dated note including what was tried.

## 5. Word budgets and visible-word estimate

Range for 30 minutes: floor 0.6 x 150 x 30 = **2,700**; ceiling 6,750.

| Text | Words |
|---|---|
| Read in time: opening 60, S1 to S4 200 each, worked example 180, summary 50 | 1,090 |
| Exercise prompts and options (inside "do" minutes): warm-up 40, check 1 60, checks 2 to 4 60 each, faded 110, challenge 100, summary prompt 25 | 515 |
| Headings, header details, contents list, labels, figure text and captions, table, code | 250 |
| Folded: warm-up answer 70 | 70 |
| Folded: check 1 solution with the arithmetic and why "it fits" is not enough, 100; checks 2 to 4, why the right option is right and each wrong one wrong, 90 each | 370 |
| Folded: faded solution with the reason for each cut and what is lost, 160 | 160 |
| Folded: challenge sample solution with reasons and the self-check, 220 | 220 |
| Go further and closing (untimed) | 100 |
| **Estimated total** | **about 2,775** |

This is just above the floor, with no padding. `data-why` attributes are not counted by `.claude/tools/wordcount.py`, so the folded text in each check must carry the full per-option reasoning (also needed without scripts). If the measured page falls under 2,700, add only missing reasoning to the faded and challenge solutions or definitions at first use, at most about 100 words; otherwise leave it under.

## Notes for the writer

- No sources are on file. Search, open and cite them (token rule of thumb, context window, retrieval, agent memory), and record them in `RESOURCES.md`.
- Misconceptions to address where they bite: "the model remembers our earlier chat by itself" (S2, S3); "a big enough window means just send the whole manual" (S1); "a page citation means the answer is right" (S4). No ids are given for these in the files read, so do not invent any.
- `NOTES.md` mentions quiz 0001, which covers the loop and is ungraded. The quiz was not opened for this plan. S2 necessarily states that each step is a separate call; do not frame the warm-up or checks as quiz questions.

## Risks

- **No spare time.** The plan uses all 30 minutes. A newcomer who is slow with the arithmetic in check 1 or the faded task may run 3 to 5 minutes over. If a section runs long in drafting, shorten its text; do not borrow from exercises.
- **S4 is the densest section** (three terms plus failures and guards in 200 words). Keep the guards as a short list. S3 is next, with four implications; one sentence each.
- **Challenge solution** at 220 words takes most of its 1.5 comparison minutes. Lead with the self-check list.
- **Length floor margin is small** (about 75 words).
