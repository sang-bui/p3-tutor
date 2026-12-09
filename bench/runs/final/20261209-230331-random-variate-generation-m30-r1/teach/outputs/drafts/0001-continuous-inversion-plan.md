# Plan: lesson 0001, continuous-inversion

Objective O2: "Generate continuous random variates using inverse cumulative distribution functions."
Requested: 30 minutes. Planned: 29.5 minutes.
Lesson file: `lessons/0001-continuous-inversion.html`.

## 1. Goal

By the end, the learner can take a simple continuous PDF or CDF, solve F(X) = U for X, write it as a Python sampler, and check its output against a probability from F.

Starting point: they can do discrete inversion with a cumulative table, integrate, and program in Python. Continuous inversion is new. They sometimes compare u with an individual probability instead of a cumulative one, and have miscounted an inclusive integer range.

## 2. What the lesson teaches

### Teach

| Idea | What the learner must understand | What it implies for their design |
|---|---|---|
| A. From table to curve | Discrete inversion finds the first cumulative boundary above u. A continuous CDF is the same thing with no jumps: u is a height on the vertical axis, and X is the x where the curve reaches it. That map is the **inverse CDF**, F^-1 (also called the quantile function, mentioned once). | u goes into F^-1, not into F. u is compared with cumulative probability, never with the density f(x), which is not a probability. |
| B. Why it works | For U uniform on (0,1), P(U <= p) = p. F is increasing, so F^-1(U) <= x exactly when U <= F(x). So P(X <= x) = F(x). | The output has the target distribution exactly, not approximately. One uniform gives one sample, with no rejected draws. Assumes F is continuous and strictly increasing where the values lie (say so in one sentence). |
| C. The recipe | Get F (integrate f from the lower end of the **support** if only f is given), set F(x) = u, solve for x, keep the solution that lies in the support. | A square root has two candidates and only one is a possible value. Starting the integral at 0 when the support starts elsewhere gives a wrong F. Quick test: F is 0 at the lower end and 1 at the upper end. |
| D. In Python, safely | `random.random()` returns values in [0, 1), so it can be exactly 0 but never 1. | For the exponential use `math.log(1 - u)`: `math.log(u)` crashes at u = 0. 1 - U is also uniform, so both forms give the same distribution, but only one is always safe. Cost is one uniform and one or two math calls per sample. In real code, use a library sampler when one exists (`random.expovariate`). |
| E. Check the sampler | Draw many samples (100,000, seeded) and compare the fraction <= x0 with F(x0). | A match within about 0.005 is expected sampling noise at this size; a larger gap means a bug. Seeding makes a run repeatable. |
| F. When you cannot solve for x | Some CDFs have no formula for the inverse. The normal is the usual example. | Standard remedies: a library inverse (`statistics.NormalDist(mu, sigma).inv_cdf(u)`, which rejects u = 0, so redraw in that case); or solve F(x) = u numerically by **bisection** (halve an interval that contains the answer, about 30 times), which costs about 30 evaluations of F per sample. Acceptance-rejection is the other route and gets its own later lesson. |

New terms: 4 (inverse CDF, support, "closed form", bisection). "Quantile function" is only an alias. At most two arrive in any one section.

The learning record's weak spots are rechecked inside the lesson: cumulative versus individual probability in the warm-up and in idea A; inclusive range counting in one warm-up question.

### Practitioner checklist

| A practitioner would expect | Status |
|---|---|
| Derive and apply F^-1 | Taught (A, C) |
| Why the output has the right distribution | Taught (B); the mission asks for it |
| Get F from a PDF | Taught (C) |
| Choose the right root | Taught (C), used in the faded task |
| Endpoint u = 0 | Taught (D), and in F for `inv_cdf` |
| Verify a sampler empirically | Taught (E) |
| What to do with no closed-form inverse | Taught briefly (F): remedies named, bisection described, not practised |
| Acceptance-rejection | Later lesson (separate mission goal) |
| Comparing efficiency across methods | Later lesson, after acceptance-rejection; this one states only the cost of inversion and bisection |
| Piecewise CDFs | Further reading: same recipe with a branch on u, but needs its own example |
| Flat stretches or jumps in F (generalized inverse) | Further reading: no example here needs it |
| Writing a bisection solver | Further reading: the learner can meet the objective with closed forms and library calls |

### Further reading (links only in "Go further", one line each, no teaching text)

- Piecewise CDFs, such as the triangular distribution.
- The generalized inverse, inf{x : F(x) >= u}.
- Implementing bisection or Newton's method for F(x) = u.

### Leave out

- Vectorised NumPy sampling: a speed technique, not part of the skill.
- Floating-point accuracy in far tails (`log1p` and similar): too fine for a first lesson.
- The name and theory of the probability integral transform: idea B gives the part that is needed.
- Common random numbers and other variance reduction: a different objective.
- How uniform numbers are generated, multivariate sampling, MCMC: out of scope in `MISSION.md`.

## 3. Lesson in order

"Words" is the text read or looked at in that line's minutes, excluding folded text (budgeted in section 5).

| # | Section or exercise | Kind | Min | Words | New terms | What the learner does |
|---|---|---|---|---|---|---|
| 1 | Opening: the win and why a simulation needs it | read | 0.5 | 70 | none | Reads. |
| 2 | Warm-up: two recall questions | do | 2.0 | 60 | none | Picks an outcome from a discrete table; counts an inclusive integer range. |
| 3 | From a table to a curve (idea A). Intuition first: a stair-step CDF beside a smooth one, u read across and down. Example: F(x) = x/10 for a bus arriving within 10 minutes, u = 0.3 gives 3. One figure. | read | 2.5 | 220 | inverse CDF | Reads and traces the figure (about 1.5 min words, 0.5 figure, 0.5 new idea). |
| 4 | Check 1 | do | 1.0 | 50 | none | Reads a value off a non-linear CDF. |
| 5 | Why it gives the right distribution (idea B). Plain-words version first (a stretch where F climbs by 0.2 catches 20% of the u values), then the three-step line of algebra. | read | 2.5 | 200 | support | Reads (about 1.3 min words, 1.2 for the argument). |
| 6 | Check 2 | do | 1.5 | 50 | none | Computes a probability for X = sqrt(U) and says why in one sentence. |
| 7 | Worked example: exponential gaps between server requests (ideas C, D, E) | read | 4.0 | 250 plus about 70 of code | none | Follows the algebra, predicts the safe log form, reads a code block of about 10 lines (about 1.7 min words, 1.5 code, 0.8 working through the steps). |
| 8 | Faded task | do | 4.0 | 110 | none | Fills in the missing steps for a new density. |
| 9 | When you cannot solve for x (idea F) | read | 1.5 | 130 | closed form, bisection | Reads, including a one-line `inv_cdf` call. |
| 10 | Independent challenge | do | 8.5 | 70 | none | Builds and justifies a sampler from a PDF. |
| 11 | Summary, three or four lines | read | 0.5 | 60 | none | Reads. |
| 12 | Explain it back | do | 1.0 | 25 | none | Writes two sentences: why does F^-1(U) have CDF F? |
| | **Total** | | **29.5** | | **4** | |

Sum: 0.5 + 2 + 2.5 + 1 + 2.5 + 1.5 + 4 + 4 + 1.5 + 8.5 + 0.5 + 1 = 29.5 minutes.
Reading: 11.5 minutes. Doing: 18 minutes.

## 4. Practice progression

Every check and the faded task use two folds, because `PREFERENCES.md` asks for a chance to self-correct: first a short hint ("if your answer differs, look at this and try again"), then the full solution with why each tempting wrong answer is wrong. Prompts ask the learner to write their answer before opening either.

### Warm-up recall (2 min; discrete inversion)

1. Outcomes A, B, C have probabilities 0.5, 0.3, 0.2, and u = 0.6. Which is generated? Answer: B (cumulative 0.5, 0.8). The wrong answer to address: comparing u with the individual probabilities.
2. How many integers are in 3 to 7 inclusive? Answer: 5, which is 7 - 3 + 1. Note that a continuous interval from 3 to 7 has length 4, with no "+1".

### Check 1 (1 min; idea A)

F(x) = x^2 on [0, 1] and u = 0.25. What is x? Answer: 0.5. Tempting wrong answer: 0.0625, from putting u into F instead of solving F(x) = u.

### Check 2 (1.5 min; idea B)

A program returns X = sqrt(U). What is P(X <= 0.6), and why? Answer: 0.36, since sqrt(U) <= 0.6 exactly when U <= 0.36. Tempting wrong answers: 0.6 (treats X as uniform) and about 0.77 (takes the square root of 0.6).

### Worked example (4 min; ideas C, D, E)

Requests reach a server at 2 per second; simulate the gap between them. F(x) = 1 - e^(-2x) for x >= 0. Set equal to u, solve: x = -ln(1 - u) / 2. At u = 0.5, x is about 0.347 s. Code with `random.random()` and a seed. Explain `log(1 - u)` against `log(u)`. Check: the fraction of 100,000 gaps <= 0.5 should be close to 1 - e^(-1), about 0.632. One sentence pointing to `random.expovariate`.

### Faded task (4 min; ideas C, E)

A job's duration in seconds has f(x) = x/8 on [0, 4]. The page gives the step headings; the learner fills them in:
1. F(x) = integral of ___ from ___ to x = ___ (x^2/16)
2. Set F(x) = u and solve: x = ___ (4 sqrt(u); say why not the negative root)
3. Complete `return ___` in the function.
4. At u = 0.25, x = ___ (2). The fraction of samples <= 1 should be near ___ (1/16 = 0.0625).

Time: read 0.5, steps 1 and 2 1.5, steps 3 and 4 1.0, compare 1.0.

### Independent challenge (8.5 min; ideas A, C, D, E)

Prompt: "Your load test needs file sizes in MB with density f(x) = 3/x^4 for x >= 1 (0 otherwise). Write a Python function that returns one file size using only `random.random()`. Then give one probability your samples should match, so someone else can tell your function is right."

No steps, hints or worked formulas. Running the code is welcome but the answer does not depend on it.

It is new relative to the earlier tasks: the support starts at 1 and has no upper end, and the exponent is negative.

Expected answer: F(x) = 1 - x^-3; X = (1 - u)^(-1/3); for example P(X <= 2) = 7/8 = 0.875.

| Step a newcomer takes | Min |
|---|---|
| Read the problem and decide how to start | 0.5 |
| Integrate from 1 to x to get F, and check F(1) = 0 | 2.0 |
| Set F(x) = u and solve with the negative exponent | 2.0 |
| Write the function, thinking about u = 0 | 1.5 |
| Pick x0 and compute F(x0) | 1.0 |
| Test their answer, correct it, compare with the solution | 1.5 |
| **Total** | **8.5** |

After the attempt, offer two folds. "Test your answer": u = 0.875 should give 2 (note that a version using u in place of 1 - u gives about 1.05 here and can still be correct in distribution, but check what it does at u = 0). Then the full solution, with branches for: integrating from 0; inverting f instead of F; a sign or exponent slip in the algebra (calculation mistake, not a concept mistake); using u^(-1/3), which raises `ZeroDivisionError` at u = 0. Label each branch as a concept mistake or a slip, as the learner's feedback preference asks.

## 5. Visible words

Length range for 30 minutes: 2,700 (0.6 x 150 x 30) to 6,750.

| Text | Words |
|---|---|
| Read in the time: sections 1, 3, 5, 7, 9, 11 | 930 |
| Exercise prompts: lines 2, 4, 6, 8, 10, 12 | 365 |
| Code blocks | 100 |
| Headings, figure labels and caption | 100 |
| Folded: warm-up answers with the reason and the wrong route | 120 |
| Folded: check 1, hint, reasoning, wrong-answer feedback | 180 |
| Folded: check 2, hint, reasoning, both wrong answers | 220 |
| Folded: faded task, hints, each step's reasoning, likely mistakes | 350 |
| Folded: challenge, test value (50), solution with reasoning for each step (220), four mistake branches (260) | 530 |
| Folded: model answer for explain it back | 70 |
| Not timed: Go further and closing reminder | 90 |
| **Estimated total** | **about 3,055** |

The total clears the floor by about 350 words with no extra material. The folded text is all feedback or solution reasoning. Mistake branches are written to be read selectively (each stands alone under a short label), so the learner does not need to read all of them within the exercise minutes.

### Risks

- The margin is only 0.5 minutes. The challenge is the most likely overrun: negative exponents may cost a rusty learner 2 or 3 extra minutes. If the writer needs to shrink it, drop the "one probability your samples should match" part (saves about 1 minute); do not add hints.
- Idea B is the hardest reading. Keep it to the one argument; no formal proof language.
- Idea F is read but not practised. That is deliberate: the objective is met through inversion with formulas, and practising bisection would not fit.

## Notes for the writer

- Concrete example before formula in every section; Python throughout; conversational and direct, no praise filler.
- No earlier lesson or `RESOURCES.md` exists. Sources for the citations and "Go further" still need to be found.
- Do not turn the further reading items into text on the page beyond their one-line link descriptions.
