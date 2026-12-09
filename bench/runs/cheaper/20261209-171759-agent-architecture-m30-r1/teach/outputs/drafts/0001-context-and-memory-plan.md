# Plan: lesson 0001, context-and-memory (objective O3, 30 minutes)

Objective O3: "Explain context and memory in an agent: the context window, what is kept between steps and between sessions, and retrieval and notes as memory."

Workspace state: no earlier lessons and no `RESOURCES.md`. The sources named in the task are Anthropic's "Effective context engineering for AI agents" (primary) and IBM's "What is AI agent memory?". I could not open either from this plan, so the writer must check every claim and link against the pages. Learner: Riley, a senior design team member building a makerspace assistant. Comfortable in Python, has never called a model from code, small budget, likes intuition first, then a concrete example, then problems to solve, and concise text.

## 1. Goal

At the end, Riley can take a makerspace assistant request and say what is in the model's context at each step, what is lost when the session ends, and where each piece of information should live (in context, retrieved from the manuals, or saved as a note). Riley can also give the cost or reliability reason for that choice.

## 2. What to teach, read further, leave out

### Teach

| Idea | What Riley must understand, and what it implies for the design |
|---|---|
| Token and context window | A token is a chunk of text (a word or part of one). The context window is everything the model is given in one call, and it has a fixed maximum. Implication: model usage is billed by tokens, so a bigger context costs more money and time. (Record 0001 flagged that tokens are untaught.) |
| The history is re-sent every step | The model keeps nothing between calls. At each step the program sends the whole history again (goal, tools, earlier tool results). Implication: a long manual pasted in once is paid for again on every later step. This is the budget point for the sponsor. |
| Context rot (more is not better) | Accuracy on details falls as the context grows, so the context is a limited resource even below the maximum. Implication: put in only what the next step needs. |
| Kept between steps vs between sessions | Between steps: the program appends to a message list (short-term memory). Between sessions: nothing is kept unless the program saves it. A new session starts empty. Implication: the assistant will not know a student's training status next visit unless it is stored outside the model. |
| Standard fix for a full or costly context | Clear old tool results that are no longer needed, and compaction (summarize the history and continue with the summary). Implication: a summary can drop a detail, so keep the facts that matter (the booking made, the machine, the time). Taught because the plan opens the limit and cost problem. |
| Retrieval | Do not paste the manual. Split it into chunks, find the few relevant to the question, and put only those in context (just-in-time). Implication: cheaper and less noisy, but it can miss the right page. Standard handling: return the source (manual and page) with each chunk so the answer can be checked, and retrieve again with a different query if the result is poor. Embeddings are named in one sentence as one way to find similar chunks; keyword search is the other. |
| Notes as memory (long-term memory) | The assistant writes short facts to storage outside the context (a file or database) and reads them back at the start of a later session. Implication: it survives sessions and costs only the tokens of the notes read back. Risks and standard handling: notes go stale, so date them and treat the booking calendar as the source of truth for availability; store only what is needed, such as "completed laser cutter safety training on <date>". |

New terms: token, context window, context rot, compaction, short-term vs long-term memory, retrieval, chunk, notes. That is 8, spread at 2 to 3 per reading section. "Embedding" is named only and not counted as taught.

### Further reading (the objective can be met without it)

- Prompt caching, which lowers the cost of the repeated part of the history. It is a provider feature with its own rules, and the mission excludes comparing providers. Pointer only.
- IBM's types of long-term memory (episodic, semantic, procedural). Useful vocabulary, but short-term vs long-term is enough for the design decision.
- Retrieval tuning (chunk size, hybrid search, reranking). The lesson teaches the idea and its main failure, not the tuning.
- Sub-agents that work in a clean context and return a summary. It belongs with the later multi-agent objective, so say that in one line.

### Leave out

- Specific context-window sizes and prices, which change and vary by provider and are out of scope.
- Vector database products and how embeddings are computed (math inside models is out of scope).
- Privacy and retention law for student data. Worth raising with the team, but too large to open here. Mention in the recap as a question for the design review, without teaching it.
- Writing tool descriptions (another objective).

## 3. Lesson in order

Sum of minutes: 2 + 4 + 2 + 4 + 4 + 3 + 4 + 7 = **30**.

| # | Section | Kind | Min | Read-time words | New terms | What the learner does |
|---|---|---|---|---|---|---|
| 1 | Warm-up recall | do | 2 | 150 | none | Recalls the laser-cutter loop from record 0002. Question: on the second model call, what does the model receive? Writes two lines, opens the folded answer. |
| 2 | What the model sees: tokens, window, cost, rot | read | 4 | 375 | token, context window, context rot | Reads with the makerspace example (80-page manual). Intuition first: the context is a desk of limited size, and the model reads the whole desk on every call. |
| 3 | Check 1: what a pasted manual costs | do | 2 | 100 | none | Calculation: a 3,000-token manual section pasted for a 4-call request vs a 500-token retrieved chunk. Input tokens re-sent are 12,000 vs 2,000. Writes both numbers and one sentence on why the first is worse. |
| 4 | Between steps and between sessions | read | 4 | 300 plus about 120 of code | compaction, short-term vs long-term memory | Reads a 12-line Python `messages` list that grows each step, then a one-paragraph note that the list is gone when the program ends. Then the standard fixes for a full context. Code time is counted in the 4 minutes. |
| 5 | Retrieval and notes | read | 4 | 375 | retrieval, chunk, notes | Reads how the assistant finds the right page in a long manual and what it saves about a student. Also the failure of each (missed page, stale note) and the fix. |
| 6 | Worked example | do (study) | 3 | 300 | none | Follows a returning student asking to book the laser cutter. A table with one row per step shows context contents, what was retrieved, what was saved. Riley covers the right column and predicts each row before reading it. |
| 7 | Similar task, steps faded | do | 4 | 200 (task) | none | New request: a student who wants a 3D printer slot after asking about filament. Given: step 1 filled (what is in context at call 1). Riley fills the 3 remaining steps: how many tokens are re-sent by call 4, which tool result to clear, what to write as a note. |
| 8 | Final challenge and recap | do | 7 | 200 (task) plus 100 recap | none | Independent task, no steps or hints (see section 4). |

Totals: 30 minutes. Reading-time words: 150 + 375 + 100 + 420 + 375 + 300 + 200 + 300 = about 2,220 (this includes code, task statements and the worked table).

### Text not read in the time (folded solutions and feedback)

| Where | Words | What it holds |
|---|---|---|
| Warm-up answer | 120 | The reasoning: the model receives the goal, the tool list, its own earlier request and the tool's result, because each call is separate and the program runs the tool. This also covers the point the quiz tests. |
| Check 1 answer | 200 | Both calculations, the reason (history re-sent), and feedback for the common slip of counting the manual once. |
| Faded task answer | 350 | The filled steps with reasons, and feedback for a wrong choice such as clearing the booking result that must stay. |
| Final challenge model answer | 450 | The answers with the cost or reliability reason for each, and what a weaker answer looks like. |
| Recap and references | 160 | Three-line recap, the link to each source (with the exact article titles), and the note that the privacy question and prompt caching are for later. |

About 1,280 words, plus the reading-time total, gives the estimate in section 5.

## 4. Practice progression

1. **Warm-up recall (2 min).** Situation: "Is the laser cutter free on Friday?", the request Riley traced in the last session. The learner states what the model receives on the second call. It uses the loop and the fact that the model knows only its input.
2. **Check in the sections (2 min, after section 2).** Check 1 above. It uses the token, the window and the re-sending of history.
3. **Worked example (3 min).** A returning student, whose training status was saved as a note last month, asks to book the laser cutter. Rows: (1) the session starts, notes are read, and the context holds the goal, tools, and one note; (2) the assistant retrieves 2 chunks of the manual on the material limits, with the page for each; (3) the calendar tool returns Friday's free slots; (4) the booking is made; (5) the assistant writes a note "booked, laser cutter, date" and the session ends, so the context is gone but the notes remain. This uses all seven taught ideas.
4. **Similar task, steps faded (4 min).** A 3D printer question about filament, then a booking. Step 1 is done for Riley as a model. Riley completes steps 2 to 4 (the re-sent tokens, the result to clear, the note to write). It uses the history, clearing, and notes.
5. **Independent challenge (7 min), no steps or hints.** Prompt: "Your assistant answers from an 80-page laser cutter manual, checks the calendar, and books slots. For each of these four items, decide where it lives (in the context for the whole request, retrieved only when needed, saved as a note, or not kept) and give the cost or reliability reason: (a) the manual; (b) a student's completed safety training; (c) the calendar result from ten steps ago; (d) tonight's free slots." It combines context cost with retrieval and notes. The model answer in the fold covers the stale-note and missed-page failures.

### Steps a newcomer needs for the final challenge (to size it)

| Step | Min |
|---|---|
| Read the scenario and the four items | 1 |
| Decide where each item lives (4 decisions, about 30 seconds each, written in a line each) | 2 |
| Write the cost or reliability reason for each (short, one sentence each) | 2.5 |
| Compare with the folded model answer and note any gap | 1 |
| Read the recap and the further-reading list | 0.5 |
| Total | 7 |

This only fits because the challenge was cut to four items with one decision each, and no design for retrieval or compaction details. If the writer adds a fifth item or asks for a diagram, the challenge no longer fits and must lose an item rather than minutes.

## 5. Word estimate and risks

- Range for 30 minutes: floor 2,700 (0.6 x 150 x 30), centre 4,500, ceiling 6,750.
- Estimate: about 2,220 read-time words plus about 1,280 folded words, which is **about 3,500 visible words**, so it is above the floor and inside the range. The gap to the floor was closed only with worked-solution reasoning and check feedback, which Riley needs, and not with further reading.
- Per-section budgets are caps for the writer: sections 2 and 5 at 375, section 4 at 300 plus code, the worked example at 300. A careful writer should not go above these.
- Risks:
  - Sections 2 and 5 each have 3 new terms; if the writer is tempted to add embeddings or caching, cut instead.
  - The faded task (4 minutes) is the tightest, since it involves three small decisions plus arithmetic. If it runs long, cut step 2 (the token count), because check 1 already covers it.
  - Riley's quiz 0001 has not been graded, so it is not known whether the "program runs the tool, each step is a separate call" point is secure. The warm-up and the folded answer in it touch this point again at low cost.
  - Claims from the two source articles are unchecked here. Name the Anthropic terms (context rot, compaction, just-in-time retrieval, note-taking) only as the article uses them, and do not give figures.
