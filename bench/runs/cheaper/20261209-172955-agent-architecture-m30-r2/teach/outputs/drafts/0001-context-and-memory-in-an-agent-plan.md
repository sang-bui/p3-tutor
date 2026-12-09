# Plan: lesson 0001, context-and-memory-in-an-agent (O3, 30 minutes)

## 1. Goal

At the end, Riley can take a request to the makerspace assistant and decide, with one reason each, what stays in the context window, what is saved as a note between sessions, and what is fetched from the manuals on demand. Riley can also say what each choice costs in tokens.

Learner facts used: Riley knows the agent loop and that a model only knows its training plus the text it is given (records 0001, 0002). Riley has not met tokens, so tokens are taught here, briefly, because cost depends on them. Riley wants a concrete example first, Python where useful, and problems over notes (PREFERENCES.md). Quiz 0001 has not been graded, so the warm-up also re-checks "each step is a separate model call, and the program runs the tool".

## 2. Teach, further reading, leave out

### Teach (and what the learner must understand)

1. **Token and context window.** A token is a chunk of text, roughly three-quarters of a word. The context window is everything the model sees in one call: instructions, tool definitions, history, tool results. It has a hard limit. Cost is charged per token, so a long context costs money. Even below the limit, a very full context makes the model less reliable at using what is in it ("context rot": attention is a finite budget). Implication: put in only what the next step needs.
2. **Between steps: the model keeps nothing.** Each loop step is a new call, and the program re-sends the whole message list. So tokens grow every step (a big tool result is paid for again on every later step). Implication: cost per request grows faster than the number of steps. Shown with a small `messages` list in Python and a numeric check.
3. **Handling a full or costly context (the standard remedies for idea 2).** Clear old tool results that are no longer needed. Compaction: summarize the history and continue from the summary. Say plainly what is lost (detail) and that a step's result should be trimmed or fetched small in the first place.
4. **Between sessions: memory is saved text outside the model.** The model does not learn from a chat. Memory means the program writes facts to a store (a notes file) and loads or retrieves them in a later session; a notes file written by the agent and read via a tool is the simple form. Decide what to save (training status, preferences) and what not to (whole chats). Costs and limits: notes loaded into every context cost tokens every call, so keep them short or retrieve them; notes can go stale, so save facts with a date, and keep the real source of truth (calendar, training records) in a tool and not in notes.
5. **Retrieval: finding the right page in a long manual.** A manual is far too big to put in every context. Split it into chunks, turn each into an embedding (numbers that place text with similar meaning close together), and search by meaning for the chunks nearest the question. Just-in-time: the agent calls a search tool when it needs a page, and the chunks come back as a tool result, which then sits in the context and costs tokens until cleared. Implications: chunk size trades missed context (too small) against wasted tokens (too large); retrieve a few chunks, not many; the search can return the wrong chunk, so the assistant should be able to search again or say it did not find it.
6. **Context versus memory versus retrieval as one decision.** Context is what is in this call, memory is what outlasts the session, retrieval is how stored material gets back into context.

New terms: token, context window, compaction, memory (notes), retrieval, chunk, embedding. That is seven, two of them (chunk, embedding) kept to one or two sentences each. "Context rot" is described in a sentence, not as a term to learn.

### Further reading (not needed to meet O3)

- Sub-agents as a way to keep context small: belongs to the multi-agent lesson later in the mission.
- Prompt caching (cheaper repeated prefixes): a real cost lever, but it needs API knowledge Riley does not have yet. Mention it only as a link.
- Context editing and the memory tool's API details, embedding models, vector databases, chunking strategies and rerankers: implementation detail for later, after the architecture is chosen.
- Sources: Anthropic engineering, "Effective context engineering for AI agents"; Anthropic, "Managing context on the Claude Developer Platform"; Cloudflare Agents docs, Context page; the AWS article on chunking and embeddings in RAG. Link them in a short list at the end.

### Leave out

- How attention works inside the model (out of scope in MISSION.md: math inside models).
- Exact tokenizer rules and any vendor's window sizes or prices (they change, and vendor comparison is out of scope).
- Privacy and consent rules for storing student data: real, but it is a team policy topic; one clause may flag it, no teaching.
- Fine-tuning as "memory" (out of scope).

## 3. Lesson table

| # | Section | Kind | Min | Word budget (read in the time) | New terms | What the learner does |
|---|---|---|---|---|---|---|
| 1 | Goal line and warm-up recall | do | 2 | 60 intro + 80 prompt | none | Writes, from memory, the loop for "Is the laser cutter free on Friday?" and what the model is sent at step 2. Compares with the folded solution. |
| 2 | Context window and why steps cost more each time | read | 3 | 300 incl. a 10-line Python `messages` snippet | token, context window | Reads: the window is everything in one call, the model is stateless, the program re-sends the list, cost is per token, a full context degrades quality. |
| 3 | Check 1: cost of a four-step request | do | 1.5 | 80 prompt | none | Numeric: 3,000-token start, each tool result adds 1,000 tokens; total tokens sent over 4 calls (3,000 + 4,000 + 5,000 + 6,000 = 18,000, not 6,000). One sentence on why. |
| 4 | When the context gets too big | read | 2.5 | 250 | compaction | Reads: clear stale tool results, compact into a summary, keep results small; what each loses. |
| 5 | Memory between sessions | read | 2.5 | 280 | memory (notes) | Reads: the model forgets at session end; notes saved by a tool and loaded next time; what to save, cost of loading, staleness, real data stays in tools. |
| 6 | Retrieval from a long manual | read | 3 | 300 | retrieval, chunk, embedding | Reads: chunk, embed, search by meaning, return a few chunks as a tool result, chunk-size trade-off, retry or admit not found. |
| 7 | Worked example: a returning student asks about the router | read | 3 | 330 | none | Follows a returning student ("how do I change the bit on the router?"). Sorted into: in context (this chat, instructions, tool list), memory (trained on laser and 3D printer, not router, noted on a date), retrieval (the router chapter's bit-change section, 2 chunks). Shows a token tally and what would be cleared after the answer. |
| 8 | Fading task: a booking request | do | 4 | 150 prompt | none | Request: "Book me the 3D printer Saturday, and what nozzle for PETG?" Step 1 (what is in context at the start) is done for the learner; Riley does steps 2 to 4: what to read from memory, what to retrieve and as how many chunks, what to save at the end. Writes each in a line. Compares with solution. |
| 9 | Final challenge (independent) | do | 8.5 | 200 prompt | none | See section 4. |
| 10 | Links to the four sources | read | 0 | 40 (links only, not read in the time) | none | Optional. |

**Total minutes: 2 + 3 + 1.5 + 2.5 + 2.5 + 3 + 3 + 4 + 8.5 = 30.** The 3-minute reading sections hold fewer words than 3 x 150 on purpose: each carries two or three new ideas.

### Text not read in the time (folded solutions and feedback)

| Item | Words |
|---|---|
| Warm-up solution, including the "program runs the tool, each step is a new call" point | 120 |
| Check 1 solution and feedback (right arithmetic, the common wrong answer 6,000, the implication) | 150 |
| Worked-example reasoning, written out in full (counted in section 7's 330) | 0 extra |
| Fading task solution, with the reasoning for each step and a note on a plausible alternative | 300 |
| Final challenge model answer, with the cost reasoning and the acceptable variations | 400 |
| Feedback notes for the typical errors (see risks) | 100 |
| Source links and a one-line description each | 40 |

## 4. Practice progression

1. **Warm-up recall (2 min).** Situation: the laser-cutter question from record 0002. Riley lists the loop's steps and writes what the model is sent at step 2 (question, tool list, its own tool request, the tool result). Ideas used: the agent loop, and "the program runs the tool". It sets up the idea that step 2's input contains step 1.
2. **Check in the sections (1.5 min).** Numeric token tally after section 2. Idea used: re-sending history makes cost grow with every step.
3. **Worked example (3 min).** The router question with a returning student, as in the table. It models the three-way decision in the order Riley will repeat: what must be in context, what comes from memory, what is retrieved. It uses all of ideas 2 to 5.
4. **Similar task with steps faded (4 min).** The 3D-printer booking plus PETG nozzle question. Step 1 is shown as a model, so Riley does three: read the memory (what note would help and what it would cost to load), retrieve (what query, how many chunks), write a note (one dated fact). About 1.3 min each, including writing the answer and comparing.
5. **Independent final challenge (8.5 min).** Scenario with no steps or hints: "A student who last visited three weeks ago asks the assistant: 'Am I allowed to use the laser cutter, and what power should I use for 3 mm acrylic?' The sponsor's budget is small." Riley produces a table of four items and a decision for each: (a) the student's training status, (b) the laser cutter manual (80 pages), (c) the tool result from the earlier calendar check in this chat, (d) the student's name and preferred machine. For each: in context, saved as a note, or retrieved on demand, with one reason. Then one sentence on what the design costs in tokens and one safeguard against a wrong or stale answer.
   Steps a newcomer must go through and their minutes:
   - Read the scenario and the four items: 1 min.
   - Decide and write (a), (b), (c), (d), a line each, about 0.8 min per item: 3.5 min (this is the first use of the decisions without scaffolding).
   - Write the cost sentence (tokens per step, what gets loaded or retrieved): 1.5 min.
   - Write the safeguard (stale training note, so check the training record via a tool; search again if the retrieved chunk does not answer): 1 min.
   - Compare with the folded model answer and mark the gaps: 1.5 min.
   - Total: 1 + 3.5 + 1.5 + 1 + 1.5 = 8.5 min.
   The challenge is kept to four items and one safeguard on purpose. An earlier idea, a full end-to-end design of the assistant's context, was cut because it needed about 15 minutes.

## 5. Word estimate and risks

Words read in the time: intro 60, section 2 at 300, section 4 at 250, section 5 at 280, section 6 at 300, worked example 330 = about 1,520.
Prompts for exercises: 80 + 80 + 150 + 200 = 510.
Folded solutions and feedback: 120 + 150 + 300 + 400 + 100 = 1,070.
Links: 40.
**Estimated visible total: about 3,140 words**, which is above the 2,700 floor (0.6 x 150 x 30) and under the 6,750 ceiling. The words that make up the gap above the floor are all solutions, feedback, and prompts. None is further reading. The estimate implies about 21 minutes of reading by the bench's counter; the honest time, with exercises, is 30 minutes.

Risks:
- This is a dense lesson: seven new terms in 30 minutes, and the minutes are tight at sections 6 and 9. If a writer runs over the word budgets, cut the chunk-size paragraph first (keep one sentence), not the exercises.
- The fading task and the final challenge are close in shape. That is intended, but the final challenge must use a different scenario (the laser cutter) and four items, not the printer.
- The lesson must not suggest that the model "remembers" or "learns" from chats, nor that a larger window removes the need to choose. Misconception checks: the warm-up and check 1 cover the first, section 2 covers the second.
- Do not state any window size or price as fact; keep numbers as labelled examples ("say, 3,000 tokens").
- Riley may spend more than 1.5 minutes on check 1 if the idea that history is re-sent is new. Quiz 0001 is ungraded, so that is not known.
