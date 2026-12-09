# Plan: lesson 0001, context-and-memory-in-an-agent (O3, 30 minutes)

Objective O3: "Explain context and memory in an agent: the context window, what is kept between steps and between sessions, and retrieval and notes as memory."

Earlier lessons: none. Learning records 0001 (a model turns the text it is given into text) and 0002 (the agent loop) are the base. Record 0001 says tokens came up only in passing, so this lesson defines them. Quiz 0001 is ungraded, so the warm-up uses only what the records show Riley has done. No `RESOURCES.md` exists yet; the writer creates it from the three sources below.

## 1. Goal

At the end Riley can, for the makerspace assistant, say what sits in the context window at each step and why that costs money. Riley can also choose what to save between sessions and how the assistant finds the right page in a long manual, with a reason for each choice.

## 2. Teach, further reading, leave out

**Teach** (what Riley must understand, and what it implies for the design):

| Idea | Riley must understand | Implication for the design |
|---|---|---|
| Token and context window | A token is a small chunk of text. The context window is the most tokens the model can take in one call. The model sees only what is in the window. | A hard limit on how much can be shown at once. Ties back to record 0001. |
| What is kept between steps | Each loop step is a new model call, and the program re-sends the whole conversation: goal, earlier tool calls and their results. The model remembers nothing by itself. | Cost per request grows with every step, because each step re-sends all earlier text. This matters with a small sponsor budget. Tool results such as a whole manual page are the biggest items. |
| Limits of a long context: cost and context rot | A bigger window does not mean better answers. Models attend less well as the context grows (the "attention budget"), and long contexts cost more. | Do not dump manuals into the context. Keep it small and relevant. |
| Remedy for a full or noisy context: compaction and clearing | Compaction: summarise the history and continue with the summary. Clearing: drop old tool results no longer needed. The trade-off is lost detail, so keep decisions and open items. | Long sessions stay inside the limit and the budget. |
| What is kept between sessions: notes as memory | A new session starts with an empty context. Memory is information saved outside the context, such as files the agent writes and reads through tools. Sources: the memory tool keeps client-side files that persist across conversations; the cookbook has session 1 write notes and session 2, with a fresh message list, view `/memories` first. | Riley decides what to save (durable facts such as training status) and what not (one-off questions, things that go stale). Stale or wrong notes are a risk: date them, and re-check changing facts such as bookings with a live tool. Student data needs care about who can read it. |
| Retrieval: up-front vs just-in-time | Retrieval means fetching only the relevant pieces into the context instead of loading everything. Up-front loads likely pages before the model starts. Just-in-time gives the model search and open-page tools so it pulls pages as needed. Hybrid does both. | A 300-page manual cannot and should not sit in the context (cost, context rot). Just-in-time costs extra steps, so more calls, but keeps the context small. |

Complete-what-you-open check: the problems opened are the window limit, cost growth, context rot, no memory across sessions and the manual that is too long. The remedies (compaction and clearing, notes, retrieval) are all in teach. Practitioner list: tokens and window (taught), cost growth (taught), compaction (taught), notes (taught), stale notes and privacy (taught, two sentences), retrieval styles (taught), how search ranks pages (further reading below).

**Further reading** (one line each at the end):
- Embeddings, vector search and chunking. Riley can meet O3 knowing only that search finds pages; the lesson says in one sentence that search can match keywords or meaning, and the choice belongs to a later design discussion.
- Prompt caching as a cost lever. It is provider-specific, and comparing providers is out of scope.
- The other context-editing options in the Claude Developer Platform post.

**Leave out:**
- Sub-agents as a context tool. One sentence points to the later multi-agent lesson (mission goal 5), nothing more.
- Exact token counts and prices, and how tokenizers work (the math inside models is out of scope).
- Building a memory tool in code (Riley has not called a model from code yet).

New terms: 7 (token, context window, context rot, compaction, memory/notes, retrieval, just-in-time vs up-front), at most two per section. "Clearing", "hybrid" and "attention budget" are each one sentence inside a section, with no definition block.

## 3. Lesson table

Reading is at most 150 words a minute. Exercise minutes earn no words; their words go in the not-read column.

| # | Section or exercise | Kind | Min | Read words | Not-read words | New terms | What the learner does |
|---|---|---|---|---|---|---|---|
| 0 | Opening: title, time, win, tie to the mission | read | 0.5 | 70 | 0 | none | Reads the win and why the assistant needs it. |
| 1 | Warm-up recall | do | 2 | 0 | 180 | none | Two questions on records 0001 and 0002, one line each, answers folded: "what does the model see on one call?" and "list the loop steps for 'Is the laser cutter free on Friday?'". |
| 2 | S1: the context window and what is kept between steps (figure: context growing over three loop steps) | read | 2.5 | 370 | 0 | token, context window | Learns tokens and the window, then that each step re-sends everything. |
| 2c | Check 1 (mcq, four options of equal length) | do | 1 | 0 | 170 | none | Predicts which call costs more. Tempting wrong option: "the model remembers earlier steps, so only the new result is sent". Feedback on every option. |
| 3 | S2: why long contexts hurt, and compaction | read | 2.5 | 370 | 0 | context rot, compaction | Learns cost growth and context rot, then compaction and clearing as the remedy. |
| 3c | Check 2 (short answer, two sentences) | do | 1 | 0 | 150 | none | Says what a summary of a 40-step session must keep and what it may drop. |
| 4 | S3: memory between sessions as notes (figure: notes file bridging two sessions) | read | 2 | 300 | 0 | memory (notes) | Learns that a new session starts empty, how the notes file works (write in session 1, read first in session 2) and what is worth saving. |
| 4c | Check 3 (mcq) | do | 1 | 0 | 170 | none | Picks what goes in notes: training status yes, "Friday 2 pm slot is free" no (it goes stale). |
| 5 | S4: retrieval, up-front vs just-in-time | read | 2.5 | 370 | 0 | retrieval, just-in-time | Learns retrieval, the two styles, hybrid and the cost of each. |
| 5c | Check 4 (short answer) | do | 1.5 | 0 | 180 | none | For a 300-page laser cutter manual, names the style and one cost of it. |
| 6 | Worked example: a student who trained last month asks how to change the laser cutter lens; five steps showing what is in the context, what is retrieved, what is saved | read and think | 3 | 250 | 200 | none | Covers the step list, predicts each step, then compares. |
| 7 | Faded task: the same trace for a 3D printer question, steps 1 and 2 given | do | 3.5 | 0 | 300 | none | Fills three blanks (context at step 3, what is retrieved, what is saved), then compares with the folded solution. |
| 8 | Independent challenge (section 4) | do | 6 | 70 | 330 | none | Writes three decisions for the makerspace assistant, then compares. |
| 9 | Summary, explain in own words, go further, closing | read and do | 1 | 120 | 0 | none | Reads four lines, restates the main idea in one line, sees the primary source. |

**Total minutes: 0.5 + 2 + 2.5 + 1 + 2.5 + 1 + 2 + 1 + 2.5 + 1.5 + 3 + 3.5 + 6 + 1 = 30.**
Check by group: reading sections 0.5 + 2.5 + 2.5 + 2 + 2.5 = 10; checks 1 + 1 + 1 + 1.5 = 4.5; warm-up 2; worked 3; faded 3.5; challenge 6; summary 1. 10 + 4.5 + 2 + 3 + 3.5 + 6 + 1 = 30.

Read words sum to 70 + 370 + 370 + 300 + 370 + 250 + 70 + 120 = 1,920. That is 12.8 minutes at 150 a minute, and the table gives the matching rows (reading 10, worked example 3 with 250 words, challenge scenario, summary) about that. The writer must not exceed these budgets.

## 4. Practice progression

1. **Warm-up recall (2 min).** Records 0001 and 0002. Riley writes what the model sees on one call and the loop steps for the laser cutter question.
2. **Checks in the sections (4.5 min).** One after each of the four sections, with feedback on every option, using only the idea just taught.
3. **Worked example (3 min).** A student asks how to change the laser cutter lens. Five steps: (1) the context holds the goal, tool list and notes file; (2) the model searches the manual and a short list of titles comes back; (3) it opens one page and the page text joins the context; (4) it answers; (5) it saves "laser cutter training passed, date" to notes. The solution states the cost at each step, which grows, and why the whole manual never enters the context.
4. **Faded task (3.5 min).** The same shape for a 3D printer question. Steps 1 and 2 are given; Riley fills steps 3 to 5: what is in the context, what is retrieved, what is saved. Solution folded.
5. **Independent challenge (6 min), no steps or hints.** Scenario: a student, Dana, returns two weeks after her first visit and asks, "Can I book the CNC router Thursday, and what feed rate do I use for aluminium?" The CNC manual is 250 pages, and her training status was recorded last visit. Riley writes three short decisions, each with a reason:
   - (a) what stays in the context during this request, and what is dropped or summarised if it grows;
   - (b) what the assistant saves for Dana's next visit and what it deliberately does not save;
   - (c) how it finds the feed-rate page (up-front, just-in-time or hybrid) and the cost of that choice.

   It combines four ideas: the window and its cost, compaction, notes and retrieval.

   **Steps a newcomer goes through and their minutes:** read the scenario 1.0; write (a) in two sentences 1.2; write (b) 1.2; write (c) 1.2; compare with the model answer and checklist 1.4. Total 6.0. The challenge was made smaller by dropping a fourth part, a dollar cost estimate, which needs token prices the lesson leaves out. If a writer finds it does not fit, shrink the scenario; do not cut the minutes.

## 5. Word estimate and risks

- Read words at most 1,920. Not-read words: warm-up 180, checks 670, worked solution 200, faded solution 300, challenge answer 330, which is 1,680. Together 3,600, plus about 150 for headings, figure text and go-further links: about **3,750 visible words**.
- Range for 30 minutes: the floor is 0.6 x 150 x 30 = 2,700 and the ceiling 6,750. The estimate is above the floor, so no padding is needed. If the draft lands under 2,700, add words only to solution reasoning and per-option feedback, never to further reading.
- Risk 1: tight time. S1 and S2 each introduce two terms in 2.5 minutes, and tokens are new to Riley. If the writer runs over, cut the context-rot paragraph to two sentences and keep the cost-growth point, which matters most for the budget.
- Risk 2: the challenge asks for three written decisions in 6 minutes. A slow writer may need 8; keep each answer to two sentences.
- Risk 3: the memory sources are about one provider. Teach the idea (notes in persistent files, read first in a new session) and cite for the detail, without comparing products.
- Preferences to honour: intuition first, a makerspace example before each term, small Python snippets (a messages list that grows, a notes file read at start), a conversational tone, feedback that says why each wrong option is wrong, and a prompt to explain in own words.
- Figures: two, each with a `<title>` and a caption saying what to notice: (1) the context across three loop steps, growing; (2) a notes file bridging session 1 and session 2, with the context emptied between.
- Sources to cite, linked exactly as given: Anthropic, "Effective context engineering for AI agents" (primary: context rot, attention budget, compaction, note-taking, just-in-time vs up-front, hybrid); Anthropic, "Managing context on the Claude Developer Platform"; the Claude cookbook memory notebook.
- A stray empty file `drafts/0001-context-and-memory-in-an-agent-plan.md.tmp` was created by mistake while editing; it can be deleted.
