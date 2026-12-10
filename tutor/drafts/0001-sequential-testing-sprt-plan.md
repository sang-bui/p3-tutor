# Plan: lesson 0001, sequential-testing-sprt

Objective O1: understand the intuition behind sequential hypothesis testing, the mathematics behind it, and how to apply it (introductory).
Requested: 30 minutes.
Lesson file: `lessons/0001-sequential-testing-sprt.html`.

Context: the workspace has no `MISSION.md`, `NOTES.md`, `RESOURCES.md`, learning records or earlier lessons.
Prior knowledge comes from the request: mathematical statistics, advanced statistical modeling, hypothesis tests, likelihoods, p-values, Type I/II errors.
New to sequential testing.
So do not re-teach any of those, link no earlier lesson, and tie the opening to applying this to data that arrives one observation at a time (no mission is on file, so invent none).

## 1. Goal

By the end, the learner can run Wald's sequential probability ratio test on a stream of yes/no data: set the two boundaries from alpha and beta, keep the running log-likelihood ratio, decide to stop or continue, and say what breaks the error guarantee.

## 2. Choices

### Teach

| Idea | What the learner must understand | Implication for their design, and where it gets words |
|---|---|---|
| Peeking (intuition, why we need this) | Reusing a fixed-sample threshold at every look gives noise many chances to cross it. | Type I inflates: 5 looks at nominal 5% give about 14% (Spotify); at 10,000 samples it can easily be fivefold (Johari et al.). Remedy: a rule designed for repeated looks. S1. |
| Running evidence | S_n is the sum of log likelihood ratios z_i for simple H0 vs simple H1. Logs turn the product into a walk. It drifts up on average under H1 and down under H0. Bernoulli increments. | The break-even success rate is not obvious (about 0.603 for 0.5 vs 0.7). H1 must be a specific value, such as the smallest effect worth detecting, fixed before the data. S2. |
| Two boundaries (the mathematics) | Continue while a < S_n < b; stop high for H1, low for H0. a is about ln(beta/(1-alpha)), b about ln((1-beta)/alpha). Short derivation: on every path that stops high, L1 >= e^b L0; summing over those paths gives 1-beta' >= e^b alpha'. The lower boundary is the mirror image. | Smaller alpha pushes b out and costs more samples. Overshoot makes the formulas approximate; the same inequality with Wald's thresholds gives alpha' <= alpha/(1-beta). Handling: accept the slightly loose bound, or check actual rates by simulation. S3. |
| Random sample size (cost) | N is random. Average steps are roughly distance to the boundary divided by average step: E1[N] is about ((1-beta)b + beta a)/E1[z]. For 0.5 vs 0.7, alpha .05, beta .20: about 23 under H1 and 15 under H0, against about 37 for a fixed one-sided test (normal approximation). | Saves samples on average here, but a single run can take far longer than 37, especially with a true rate near break-even. Remedy: a cap fixed in advance with a stated rule at the cap, with error rates re-checked by simulation. Falling back to an unadjusted fixed test at the cap is not valid. S4. |
| Limits and the standard alternatives | The simple version needs a stated H1, independent observations from the assumed model, and boundaries fixed beforehand. | Looks in batches: group sequential tests with alpha spending (Spotify), one or two sentences. Unknown effect size or looking whenever you like in A/B tests: mSPRT and always-valid p-values (Johari et al.), two sentences. Stopping early tends to overstate the effect, so do not report the raw rate at stopping as an unbiased estimate; use an adjusted estimator or fresh data (one sentence). S4. |
| Applying it | A short Python loop that returns the decision and n. | Part of the worked example. |

### Practitioner checklist

| Expected to know | Status |
|---|---|
| Why peeking is invalid | Taught, S1 |
| LLR statistic, boundaries, decision rule | Taught, S2 and S3 |
| Where the boundaries come from; approximation and overshoot | Taught, S3 |
| Sample size cost and truncation | Taught, S4 |
| Choosing H1 | Taught, one sentence in S2 |
| Batch looks: group sequential, alpha spending | Named remedy in S4; mechanics are further reading (a separate design family, too long here) |
| Composite or unknown alternative: mSPRT, always-valid p-values | Named remedy in S4; mathematics is further reading (needs a mixture integral and martingale argument) |
| Bias of estimates after early stopping | Caveat and remedy in one sentence in S4; estimators are further reading (estimation, not testing) |
| Continuous data (normal mean SPRT) | Further reading: same recipe with another density; name it as a natural next lesson |
| Simulating actual error rates | Named as the remedy in S3 and S4; writing the simulation is further reading (does not fit) |

### Further reading (Go further only, no teaching words)

- Pocock and O'Brien-Fleming boundaries: not needed for the SPRT.
- mSPRT and always-valid inference theory (Johari et al.): beyond introductory.
- Overshoot corrections and exact boundaries: the approximation is enough to apply the test.
- Optimality of the SPRT (Wald-Wolfowitz) and the Wald identity proof: the learner needs the cost estimate, not the proof. State optimality only if an opened source supports it.

### Leave out

- History of Wald's wartime work: no job in the objective.
- Bandits and Bayesian sequential methods: different objectives.
- Generalized likelihood ratio tests, CUSUM and change detection: would add terms without helping the challenge.
- Martingale and Ville's inequality treatment: a second derivation of the same guarantee.

### New terms

Six taught: peeking (optional stopping), SPRT, boundaries, drift, overshoot, truncation.
Three named only, in S4: group sequential test with alpha spending, mSPRT, always-valid p-value.
No section introduces more than two taught terms; S4 also holds the three named ones, so give each a one-clause definition and nothing more.

## 3. Lesson table

| # | Section or exercise | Kind | Minutes | Word budget (read in time) | New terms | What the learner does |
|---|---|---|---|---|---|---|
| 0 | Opening: win, why it matters | read | 0.5 | 70 | none | Reads |
| 1 | Warm-up recall | do | 1.5 | 0 (prompt listed below) | none | Computes a likelihood ratio and says what it favors |
| 2a | S1: Why you cannot just peek | read | 1.5 | 170 | peeking, SPRT | Reads the intuition: wait for enough evidence either way |
| 2b | S1 check | do | 1.0 | 0 | none | Predicts the effect of 5 looks |
| 3a | S2: Evidence as a walk (figure of a path between two lines) | read | 2.5 (words 1.7, figure 0.4, new ideas 0.4) | 250 | drift (boundaries previewed in figure) | Reads, studies figure |
| 3b | S2 check | do | 1.0 | 0 | none | Judges which way S points |
| 4a | S3: Where to draw the lines | read | 3.5 (words 1.8, derivation 1.3, new ideas 0.4) | 270 | boundaries, overshoot | Follows the derivation |
| 4b | S3 check | do | 1.5 | 0 | none | Computes a and b for new alpha, beta |
| 5a | S4: What it costs and where it stops working | read | 2.5 (words 1.8, formula and new ideas 0.7) | 270 | truncation (plus 3 named) | Reads |
| 5b | S4 check | do | 1.0 | 0 | none | Picks a valid way to handle a sample cap |
| 6 | Worked example with Python loop | read | 3.0 (words 1.0, code 1.0, tracing the numbers 1.0) | 150, plus about 60 words of code and trace | none | Traces a run to its stop |
| 7 | Faded task | do | 3.0 | 0 | none | Finishes an error-rate monitoring test |
| 8 | Independent challenge | do | 6.5 | 0 | none | Writes a recommendation |
| 9 | Summary and explain in own words | read and do | 1.0 (read 0.4, say 0.6) | 60 | none | Reads 3 lines, explains why two boundaries |

Sum: 0.5 + 1.5 + 1.5 + 1.0 + 2.5 + 1.0 + 3.5 + 1.5 + 2.5 + 1.0 + 3.0 + 3.0 + 6.5 + 1.0 = **30.0 minutes**.
Go further and the closing line sit outside the timed lesson.

## 4. Practice progression

All numbers use natural logs. The writer should recompute them.
Say that a calculator or Python is fine.

### Warm-up (1.5 min)

H0: p = 0.5, H1: p = 0.7, data success, success, failure.
Compute L1/L0 and say which hypothesis it favors.
Answer: 0.147/0.125 = 1.176, weakly H1. Connect: today we take its log and update it per observation.

### Section checks (immediate feedback)

- S1 (multiple choice): a dashboard is tested at nominal 5% five times, stopping at the first significant look, with H0 true. Overall false positive rate: exactly 5%, about 14%, or 25%? Right: about 14% (the looks share data, so above 5% and below 5 x 5%).
- S2 (multiple choice): 0.5 vs 0.7, 3 successes and 2 failures, observed rate 0.6. Which way does S point? Increments +0.336 and -0.511, S = -0.012: very slightly H0. Wrong choices: H1 because 0.6 "looks closer to 0.7"; exactly neutral because 0.6 is the midpoint.
- S3 (calculation): alpha .01, beta .10. a = ln(.10/.99) = -2.29, b = ln(.90/.01) = 4.50. Compared with alpha .05 (a = -2.25, b = 2.89), say why b moved far more than a. Feedback should catch swapped alpha and beta.
- S4 (multiple choice): the budget caps the sample size. Valid plan: fix the cap and its decision rule beforehand and check error rates by simulation. Wrong: run an ordinary 5% test at the cap; move the boundaries after seeing the path.

### Worked example (3 min)

0.5 vs 0.7, alpha .05, beta .20: a = -1.558, b = 2.773.
Stream: 1,1,0,1,1,1,0,1,1,1,1,1,1,1.
S is 2.680 at n = 13 (continue) and 3.017 at n = 14 (stop, accept H1).
Show a compact trace (selected rows only) and a loop of about 10 lines that returns decision and n.
S4 uses the same hypotheses for its cost numbers.

### Faded task (3 min)

Canary release: H0 error rate .01, H1 .05, alpha .05, beta .10.
Given: a = -2.251, b = 2.890 (the step already done).
Learner: (i) both increments: error +1.609, clean -0.0412; (ii) fewest clean requests from the start to accept H0: 55; (iii) after 20 clean requests, how many errors in a row reject H0: S = -0.825, so 3.
Ideas: running evidence, boundaries, stopping rule.

### Independent challenge (6.5 min)

Situation, stated with no steps or hints:
A new signup page is tested against a known 10% conversion rate; the team cares if it reaches 20%.
They agreed on alpha .05 and beta .20.
After 30 visitors there are 7 conversions, and no sequential boundary was crossed earlier (state this as a fact).
A teammate ran an ordinary one-sided z-test, got p below .01, and wants to ship; failing that, they propose stopping at 40 visitors and running that z-test at 5%.
Task: "Write the reply you would send the team, with the numbers that justify it."

| Newcomer's step | Minutes |
|---|---|
| Read the situation | 0.75 |
| Compute both boundaries (a = -1.558, b = 2.773) | 1.0 |
| Compute increments (+0.693, -0.118) | 0.75 |
| Compute S = 2.14 and decide: continue | 1.0 |
| Explain why the small p-value does not license stopping | 0.75 |
| Judge the cap proposal and say what to do instead | 1.25 |
| Compare with the solution | 1.0 |
| Total | 6.5 |

Ideas combined: peeking, running evidence, boundaries, truncation.
Folded solution plus a four-item self-check (numbers, decision, peeking reason, cap remedy), phrased so the learner can tell a concept error from an arithmetic slip, as `PREFERENCES.md` asks.
Put a one-line note above the solution: check your decision and reasoning, and revise, before opening it.

## 5. Words

### Read in the time

70 + 170 + 250 + 270 + 270 + 150 + 60 = 1,240, plus about 60 of code and trace: **1,300**.

### Not read in reading time

| Text | Words |
|---|---|
| Exercise prompts and options (read within doing minutes): warm-up 50, four checks 240, faded 120, challenge 140 | 550 |
| Folded warm-up answer, with the link to today | 70 |
| Folded "Show the answer" for four checks, about 90 each, saying why each wrong answer is wrong | 360 |
| Folded faded solution with reasons | 220 |
| Folded challenge solution and self-check | 380 |
| Header, contents list, labels, headings | 110 |
| Figure labels and caption | 50 |
| Go further (primary source plus 2 to 3 verified sources) and closing line | 140 |
| Total | 1,880 |

Estimated visible words: **about 3,180**.
The range for 30 minutes is 2,700 (floor) to 6,750 (ceiling), so the plan fits with about 480 words of margin above the floor and needs no padding.
Text inside `data-why` attributes is not counted by `wordcount.py`, so only the visible folded answers carry feedback into the count.
If the page lands under 2,700, add only reasoning to the faded and challenge solutions and the check answers.

## Notes for the writer

- Concise and conversational; intuition before formulas; Python in the worked example only.
- Misconception boxes go where they bite: S1 ("each look is still a 5% test"), S3 ("the thresholds give exactly alpha and beta"), S4 ("a sequential test always finishes sooner").
- Do not claim that the average sample size near break-even exceeds the fixed-sample size: for this example it is about 25. The risk is the long tail of individual runs.
- Sources: Wikipedia SPRT page, Johari et al. Always Valid Inference, Spotify glossary on peeking. Use only URLs opened or seen in the writing session, check each cited claim, and record them in `RESOURCES.md`. The sample-size figures (23, 15, 37), the alpha/(1-beta) bound and the early-stopping bias sentence may not be on those pages: present the numbers as computed here, and verify the bias claim before citing anything for it.
- Link a community only if one is found and opened.

## Risks to the time

- The plan uses all 30 minutes, with no slack.
- S3's derivation is the tightest part; give the upper boundary in full and the lower one in a sentence.
- The challenge assumes quick calculator work; a slow start there could add 1 to 2 minutes.
- S4 is dense. If it overruns its word budget, cut each named alternative to one sentence before touching truncation.
