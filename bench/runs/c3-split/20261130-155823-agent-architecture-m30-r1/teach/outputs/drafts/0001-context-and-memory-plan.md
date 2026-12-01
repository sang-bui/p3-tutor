# Plan: lesson 0001, context and memory

- Objective O3: "Explain context and memory in an agent: the context window, what is kept between steps and between sessions, and retrieval and notes as memory."
- Requested time: 30 minutes. Planned: 29.5 minutes.
- Output file for the lesson: `lessons/0001-context-and-memory.html` (meta tags: `p3-minutes` 30, `p3-objective` O3).
- Sources: `drafts/0001-context-and-memory-research.md` (S1 to S7 below). Link only its URLs. `RESOURCES.md` does not exist, and there are no earlier lessons.

## 1. Goal

**At the end, Riley can decide, for each piece of information the makerspace assistant needs, how it gets into the model's input (and what is saved for later), and defend that choice by its token cost, limits and failure risk.**

Starting point: Riley knows that the model knows only its training plus its input (record 0001) and knows the loop at a high level (record 0002). Record 0002 says it is not yet checked that Riley sees each step as a separate model call, with the program running the tools. Section 1 therefore states both before building on them. Riley cannot yet say what tokens or the context window limit.

Style (from `PREFERENCES.md`): intuition first, one running makerspace example, a little Python, concise text, problems to work, and an attempt before any solution is shown.

## 2. What is taught

### Teach

| Idea | What Riley must understand | Design implications that get words and minutes | Where |
|---|---|---|---|
| Tokens and the context window | A token is a small piece of text. The window is all the text the model can use for one response, including the response. Instructions, tool definitions, messages, tool results and retrieved text all count (S2, S4). | **Limit:** the window is finite. Too much input can fail, for example with an error from one provider (S2). **Reliability:** more text can make accurate recall worse, even when it fits (S1, S2). **Time:** long histories can slow responses (S6). | Section 1 |
| Between steps | The program runs the tools, keeps the message list and supplies it to each new model call. In the basic stateless case it resends the list (S3). | **Money:** input tokens are counted on every call, so resent text is paid for again and totals grow with steps. Output is priced separately (S5). Say once that some services store history or discount repeated input, but the text still occupies the window (S2, S3, S5). | Section 1 |
| Between sessions | A new session does not include an old one unless the program puts something from it into the input. Saving to a file or database does not by itself show it to the model. | **Design:** decide what to save, and when to load it. **Money and limit:** loaded text takes tokens on each call that includes it. | Section 2 |
| Notes as memory | Selected facts are written outside the window and loaded later (S1). A student's stated scheduling preference is an example. | **Reliability:** a note can be missing, wrong or out of date. **Time:** deciding what to write during a request can add delay (S6). **Current records:** look up training status and bookings in their system of record instead of trusting a note. Label this as our design recommendation. A lookup is another tool use that takes time and adds tokens. | Section 2 |
| Retrieval as memory | The manual stays outside the window. It is split into small pieces (chunks), search picks the relevant ones, and the program adds them to the input (S7). Like notes, this stores outside and brings in a little. | **Money and limit:** much less input than a whole manual. A short document may fit whole but is still input on each call. **Time and money:** when search is a tool the model asks for, it can add a model call that resends history. **Reliability:** search can miss the right chunk or an exact code; a chunk can lose which machine it is about, so keep the machine and section title with it and show the source. More chunks can help find the answer but can also distract. If the passage is not found, the assistant should say so rather than guess (design recommendation). | Section 3 |

New terms: **five** (token, context window, notes as memory, retrieval, chunk). No section introduces more than two. Use plain wording for everything else: "keeps nothing for you between calls" instead of relying on "stateless", "more text can hurt recall" instead of "context rot", and "the system that holds the real record" instead of "system of record".

### Further reading (links only, not needed for the goal)

| Idea | Why it is not taught |
|---|---|
| Compaction (summarizing a long history) and clearing old tool results (S1) | The assistant's short requests can be designed without them. Teaching compaction properly also means teaching what a summary can lose. |
| Embeddings, keyword ranking (BM25) and combining them (S7) | Riley first needs to decide when to retrieve and how it can fail, not how to build the search. |
| Prompt caching (S5) | It affects the price but not what occupies the window. The one-sentence caveat in section 1 is all the goal needs. |
| Fetching on demand versus loading up front, including hybrids (S1) | The retrieval section already gives the choice Riley needs. The wider strategy is refinement. |

Use S1 as the main further-reading link, with one line on what to look for. Add S7 for how search works.

### Leave out

| Idea | Why |
|---|---|
| Framework memory APIs, checkpointers, "short-term" and "long-term" labels (S6) | Framework vocabulary adds terms. "Between steps" and "between sessions" match the objective. |
| Writing memories in the background | An implementation choice that the goal does not require. |
| Message threads and other API features beyond the one caveat | Riley is not writing API calls in this lesson. |
| Real window sizes and prices, the 200,000-token rule of thumb | They are specific to a provider or article and can date. All numbers in the lesson are invented and labelled so. |
| Training and model internals | Out of scope in the mission. |
| Workflows and multiple agents | Other mission goals. |

## 3. Lesson order and time

Reading time = words / 150, plus time for new terms and for code, tables or figures. Exercise minutes include reading the prompt, thinking, writing and comparing with the solution.

| # | Section or exercise | Kind | Min | Word budget (timed reading) | New terms | What Riley does |
|---|---|---|---|---|---|---|
| 1 | Warm-up recall | do | 2.0 | 0 | none | Writes the loop for a laser cutter availability question from memory, then predicts what the model is given on its second call. |
| 2 | S1: What the model sees at each step (includes the goal) | read | 3.5 | 260 | token, context window | Reads the explanation and a small figure of two successive calls. |
| 3 | Check 1: count the resent input | do | 2.0 | 0 | none | Adds input tokens over three calls and explains the growth. |
| 4 | S2: Between sessions, and notes | read | 3.5 | 270 | notes as memory | Reads the explanation and a short Python sketch. |
| 5 | Check 2: the saved note that was "forgotten" | do | 1.5 | 0 | none | Diagnoses the failure in one or two sentences. |
| 6 | S3: Finding the right page | read | 3.0 | 230 | retrieval, chunk | Reads the explanation and a one-line flow figure. |
| 7 | Worked example: one laser cutter request | read | 3.0 | 200 | none | Follows the placement decisions and predicts one before revealing it. |
| 8 | Similar task, steps faded: CNC router | do | 4.0 | 0 | none | Completes a partly filled design table. |
| 9 | Independent challenge: returning student, 3D printer | do | 7.0 | 0 | none | Writes a small design from a blank page, then compares. |
| | **Total** | | **29.5** | **960** | **5** | |

Sum: 2.0 + 3.5 + 2.0 + 3.5 + 1.5 + 3.0 + 3.0 + 4.0 + 7.0 = **29.5 minutes**. Reading is 13.0 and doing is 16.5. Further reading is optional and not counted.

### How the reading minutes are built

| Section | Words at 150/min | New terms | Code, table or figure | Total, rounded |
|---|---|---|---|---|
| S1 | 1.75 | 1.0 | 0.75 (figure) | 3.5 |
| S2 | 1.8 | 0.5 | 1.2 (code, at most 10 lines) | 3.5 |
| S3 | 1.55 | 1.0 | 0.45 (flow figure) | 3.0 |
| Worked example | 1.35 | 0 | 1.0 (table) + 0.65 (prediction) | 3.0 |

### Word allocation inside each section

Words in figures, code and tables are covered by their separate time and listed under the other visible words.

- **S1, 260:** goal 30; token and context window, including what counts and that output counts, 70; program runs tools and resends history on each separate call 60; money, with output priced separately and the storage and discount caveat, 55; limit, worse recall and slower responses 45.
- **S2, 270:** nothing carries into a new session unless supplied, and saving is not seeing, 70; what notes are, what to save and when to load it, 70; token cost, wrong, missing or stale notes and write delay 70; live records for training and bookings, with the lookup's cost, 60.
- **S3, 230:** why a long manual stays outside and why even a short one costs input if included whole, 45; chunks, search and adding results, and the link to notes, 65; added call, time and cost 35; missed chunk or code, lost machine name, number of chunks, source and "not found" 85.
- **Worked example, 200:** situation 40; reasons for the choices 120; what could fail 40.

The Python sketch uses plain lists and dicts and a made-up `call_model(messages)` function. It shows the list growing within a request, then a new list in a new session with one loaded note. Label it as a sketch, not a real API. It should not teach message formats.

## 4. Practice progression

All token counts are invented and must be labelled so. Put each solution in a closed `<details>` block, with an instruction to write an answer first. For wrong answers, solutions should say whether the likely error is conceptual or arithmetic.

### Warm-up recall (2.0 min)

- **Situation:** "Is the laser cutter free on Friday?"
- **Riley does:** writes the loop as a few short arrows and predicts what text the model gets after the calendar result.
- **Uses:** the agent loop (record 0002) and model input (record 0001). It sets up section 1. The solution is where Riley first checks the prediction.

### Check 1, after S1 (2.0 min)

- **Situation:** the first call has 2,000 input tokens. Each later call has 1,000 more than the one before. There are three calls.
- **Riley does:** finds the total input tokens and says in one sentence why it exceeds the size of the last call. (Total 9,000; last call 4,000.)
- **Uses:** tokens, resending between steps and cost.

### Check 2, after S2 (1.5 min)

- **Situation:** yesterday the program saved "prefers evenings" to a file. Today the assistant suggests 9 a.m. The file is intact.
- **Riley does:** names the most likely missing link and the fix.
- **Uses:** between sessions; saving versus loading into input.

### Worked example (3.0 min)

- **Situation:** a student asks, "What thickness of acrylic can the laser cutter cut, and can I book it Friday?" The manual is long, the student is returning, and the calendar and training records are available through tools.
- **Shows:** a table with four rows: manual passage (retrieve), training status (look up now), calendar (look up now), tool results so far (keep in the message list for later steps). Each row has a reason and one cost or risk. Riley predicts the training status row before revealing it.
- **Uses:** retrieval, between steps and live records versus saved facts.

### Similar task, steps faded (4.0 min)

- **Situation:** a returning student asks which bit to use on the CNC router for plywood. They said last week that they are a beginner and want step-by-step answers.
- **Riley does:** uses the same table. The manual passage row is complete. The preference row gives the choice and leaves how and when it reaches the model, plus one risk, blank. The training status row and earlier tool result row leave the choice and reason blank. That is four short blanks, each answerable in a phrase or sentence.
- **Uses:** notes, live lookup and between-step history.
- **Estimate:** read 1.0; fill four blanks 2.0; compare 1.0.

### Independent challenge (7.0 min)

- **Situation:** last week a student said, "I can only come after 5 pm." Today, in a new session, they ask how to change the 3D printer filament and to see open times on Thursday. The manual is 40,000 invented tokens. Other input is 2,000 tokens per call. Including the whole manual takes two model calls. Retrieval takes three: the first has no passages, and the next two each include 1,000 tokens of passages. For this estimate, ignore all other history growth, and say that real requests also grow with tool messages.
- **Riley does:** "Propose how the assistant should get what it needs from the manual and from last week's visit. Support your manual choice with token numbers, and name one way your design could give a bad answer and how you would guard against it." The prompt has no steps or hints. A short answer of about four sentences and two sums is enough.
- **Uses:** retrieval, notes across sessions, resend cost and reliability.
- **Reference:** whole manual = 2 x 42,000 = 84,000 input tokens. Retrieval = 2,000 + 3,000 + 3,000 = 8,000. Save the preference as a note and load it into today's input; calendar results supply the current open times. Accept any well-supported failure and safeguard. The token comparison covers input only and not search overhead, output or actual price, and the solution should say so.

| Newcomer's step | Min |
|---|---|
| Read the situation and sort out the numbers | 1.25 |
| Choose how to handle the manual | 0.5 |
| Work out and write both token totals | 1.5 |
| Decide and write how the preference is saved and reaches today's input | 1.25 |
| Think of and write one failure and safeguard | 1.0 |
| Compare with the solution and mark gaps | 1.5 |
| **Total** | **7.0** |

The challenge has already been made smaller to fit. It has two design choices and one failure. Training status and the whole-assistant placement table are practised earlier and are not asked again. Call counts and token sizes are given, and no booking is made. Do not add questions to it.

There is no separate recap or quiz. The goal's ideas come together in the challenge.

## 5. Words and risks

### Visible words

| Text | Estimated words |
|---|---|
| Section and worked example prose, timed as reading | 960 |
| Exercise prompts (within exercise minutes) | 400 |
| Figure, code and table text (within the extra reading minutes) | 200 |
| Folded solutions (comparison time is within exercise minutes; keep them short, especially for checks) | 450 |
| Title, headings, labels and instructions to attempt first | 90 |
| Further reading, not timed | 80 |
| **Total visible words** | **about 2,180** |

Budgets for individual solutions: warm-up 60, check 1 50, check 2 40, worked example reveal 30, faded task 110, challenge 160.

**Length range: this does not meet it.** `FORMATS.md` accepts 2,700 to 6,750 visible words for a 30-minute lesson. About 2,180 words estimates to about 14.5 minutes, which is roughly 520 words below the lower limit of 18 minutes. The gap exists because more than half of this lesson is exercise time, which the word count cannot see. Do not pad it. The lesson writer should report that the automated length check is expected to fail if the draft stays near this budget.

### Timing risks

- **S1 is the densest section.** It has two new terms and the cost, limit, recall and speed implications. If it runs long, shorten the wording of the caveat and examples, but keep each listed implication.
- **S3 carries several failure cases.** Use one example chunk that has lost its machine name rather than a separate example for each failure.
- **The challenge may take a slow writer more than 7 minutes**, especially on the two totals. Keep the numbers round and accept short answers. If it must shrink further, give the whole-manual total and have Riley calculate only the retrieval total.
- **Spare time is only 0.5 minute.** A careful second attempt after reading a solution, or opening further reading, falls outside the 30 minutes.
- **Prior knowledge is uncertain.** If Riley does not see that each step is a separate call, the warm-up and check 1 could take 1 to 2 minutes longer. Quiz 0001 attempts are ungraded and were not opened for this plan.
