# Plan: lesson 0001, z-or-t-one-sample-mean (O2, 30 minutes)

## 1. Goal

By the end, the learner can take an engineering experiment about one population mean, choose z or t and say why, calculate the statistic (with df for t), and say whether the assumptions let them trust it.

Starting point: can formulate simple hypotheses (record 0001); knows mean, SD, normal curves and basic sampling distributions; confuses SD with SE, is unsure about z vs t and about checking assumptions (NOTES.md).

## 2. What is taught

### Teach

| Idea | What the learner must understand, and what it implies for design | Where |
|---|---|---|
| Standard error and the shape of a test statistic | SD is the spread of single measurements; SE is the spread of sample means. Statistic = (x-bar - mu0) / SE, with mu0 taken from H0. It counts how many SEs the sample mean is from the claim; the sign gives the direction; units cancel. Cost: SE shrinks with sqrt(n), so halving it takes 4 times as many specimens. | S1 |
| z or t | The deciding question: is the population sigma known from outside this sample, for the same process and measurement method? Yes: z, with sigma. No: t, with s and df = n - 1. s is only an estimate, so t has heavier tails; this matters most for small n and fades as n grows. Implication: with few specimens, the same statistic is weaker evidence. | S2 |
| Mix-up: "n >= 30 means z" | Tempting because t and z nearly agree for large n. With sigma unknown, t is still the matching choice; z is only an approximation. | S2 |
| Assumption: random, representative sample | Check how the data were collected. A calculation cannot repair a biased sample or a miscalibrated instrument. Remedy: random selection, calibration, or narrow the claim to what was sampled. | S3 |
| Assumption: independent observations | Repeats on one part or drifting back-to-back readings are not n separate pieces of evidence, so SE looks too small. Remedy: one measurement per separately selected unit (or average the repeats to one value per unit), randomize run order, plot in time order. | S3 |
| Assumption: roughly normal population, or n large enough | Look at a dot plot or histogram for strong skew and outliers. Matters most for small n; the central limit theorem helps for larger n. "30" is a rough guide, not a guarantee. Remedy: investigate an outlier (correct or remove only with a documented cause), collect more data, or use a transformation or a nonparametric test (named only; see Go further). | S3 |
| Assumption behind z: sigma still applies | An old sigma is wrong if material, machine or method changed. Remedy: use s and t. | S3 |
| Computing it, by hand and in Python | `statistics.mean`, `statistics.stdev` (n - 1 divisor), `math.sqrt(n)`. Keep unrounded values until the end. One mention that `scipy.stats.ttest_1samp` returns t plus a p-value, covered next lesson. | Worked example |

### Practitioner checklist

| A practitioner would expect | Status |
|---|---|
| Take mu0 from H0 | taught (warm-up, S1) |
| SD vs SE | taught (S1) |
| z vs t, df | taught (S2) |
| Sample SD with n - 1 | taught briefly (worked example) |
| Check assumptions and act when one fails | taught (S3) |
| Software for the statistic | taught briefly (worked example) |
| p-values, critical values, one- vs two-sided decisions, conclusion in context | not in this lesson: next lesson on interpretation. Say so in one sentence in the summary. The statistic is calculated the same way for either alternative. |
| Statistical vs practical significance | left to the interpretation lesson, since it concerns conclusions |
| Type I/II errors and power | left out: a separate objective in the mission |

### Further reading (Go further only)

- Normal probability (Q-Q) plots: a better normality check, but a dot plot or histogram is enough to meet the objective here.
- Formal normality tests such as Shapiro-Wilk: need p-values, not yet taught.
- Transformations and nonparametric alternatives (sign test, Wilcoxon signed-rank): the standard fallback is named in S3; carrying it out is beyond this objective and the mission's scope.
- Where the t distribution and degrees of freedom come from: reasoning beyond "s is uncertain" is not needed to choose or calculate.

### Leave out

- Two-sample and paired tests, proportions, Bayesian and sequential testing: outside the objective or ruled out by the mission.
- Confidence intervals: a different task.
- Finite population correction: a special case that none of the practice needs.

## 3. Lesson table

| # | Section or exercise | Kind | Minutes | Word budget (read in time) | New terms | What the learner does |
|---|---|---|---|---|---|---|
| 0 | Opening: win and mission link | read | 0.5 | 75 | none | Reads |
| 1 | Warm-up: hypotheses | do | 1.5 | 40 (prompt) | none | Writes H0 and Ha, compares |
| 2 | S1: How far off, in standard errors? Includes figure 1 | read | 2.0 | 150 + figure | standard error, test statistic | Reads 1 min, new idea 0.5, figure 0.5 |
| 3 | Check 1 | do | 1.5 | 60 (stem and options) | none | Computes a statistic, picks, reads feedback |
| 4 | S2: Is sigma known? z or t. Includes figure 2 | read | 3.5 | 270 + figure | t distribution, degrees of freedom | Reads 1.8 min, new ideas 1.0, figure and cutoffs 0.7 |
| 5 | Check 2 | do | 1.5 | 60 | none | Chooses statistic and df |
| 6 | S3: Can you trust the number? Assumptions table | read | 3.0 | 270 total, about 90 of them in the table | independence (central limit theorem is recall) | Reads 1.8 min, new idea 0.5, table scan 0.7 |
| 7 | Check 3 | do | 1.5 | 70 | none | Spots the broken assumption and its fix |
| 8 | Worked example with Python | read | 3.5 | 200 + about 50 of code | none | Reads 1.3 min, follows arithmetic 1.2, code 1.0 |
| 9 | Faded task | do | 4.0 | 100 (stem and scaffold) | none | Completes the calculation and judgement |
| 10 | Independent challenge | do | 6.0 | 100 (situation) | none | Solves unaided, compares |
| 11 | Summary and own-words prompt | do | 1.0 | 55 | none | Reads, writes or says two sentences |
| | **Total** | | **29.5** | | 5 | |

Sum: 0.5 + 1.5 + 2.0 + 1.5 + 3.5 + 1.5 + 3.0 + 1.5 + 3.5 + 4.0 + 6.0 + 1.0 = **29.5 minutes**. Go further and the closing are optional reading outside the timed lesson. The section headings should show these minutes (round only so the shown total stays at or under 30).

## 4. Practice progression

Numbers below are computed by hand; the writer should verify them. Cutoff values and rules of thumb need a source opened by the writer. I did not open quizzes or keys.

**Warm-up (recall).** Resistors are meant to average 220 ohm; an engineer asks whether a new batch differs. Write H0 and Ha. Answer: H0: mu = 220, Ha: mu != 220. This supplies mu0 for S1.

**S1 example and figure 1.** Same resistors: n = 16, x-bar = 222, s = 4. SE = 1, so the mean is 2 SEs above the claim. Figure: a wide curve (single resistors, SD 4) and a narrow one (means of 16, SE 1) on one axis. Do not choose z or t yet.

**Check 1 (SD vs SE).** Bolts: target 50.00 mm, n = 36, x-bar = 50.05, SD 0.12. How many standard errors from target? Options: 0.42 (divided by SD), 2.50 (right), 15.0 (divided SD by n, not sqrt(n)). Vary the position.

**S2 figure 2.** t with df = 4 against the standard normal. Give the half-width holding the middle 95%: df 4: 2.78; df 15: 2.13; df 49: 2.01; z: 1.96. Use only to show spread, with no decision rule.

**Check 2 (z or t).** 60 randomly chosen sensors, one reading each; mean and SD both come from these readings; no earlier record of spread. Options of equal length: z because n is large; t with 59 df (right); t with 60 df.

**S3 table.** Columns: assumption, how to check, what to do if it fails. Four rows, matching the four assumption ideas above.

**Check 3 (assumptions).** Eight readings taken back-to-back on one 3D-printed bracket are used to make a claim about the mean width of all brackets. Pick the best fix: take 80 readings on that bracket; measure eight randomly chosen brackets (right); switch from t to z.

**Worked example (t, raw data).** Tensile strength of printed specimens; claim mu = 50 MPa; nine separately printed, randomly selected specimens: 52.1, 49.8, 51.5, 50.9, 52.4, 50.2, 51.8, 49.9, 51.4. Steps with reasons: state H0; sigma unknown so t; check randomness, independence and a dot plot (figure 3: no outlier or strong skew, though nine points cannot prove normality); x-bar = 51.11, s = 0.962, SE = 0.321, t = 3.46, df = 8; say in words "about 3.5 estimated standard errors above 50". Then the short Python version.

**Faded task (t).** Battery runtime; claim mu = 10.0 h; 12 batteries drawn at random from a lot, each tested once: 8.72, 8.92, 9.12, 9.32, 9.42, 9.52, 9.72, 9.82, 9.92, 10.12, 10.32, 10.52. Given: H0, x-bar = 9.62, s = 0.554. Learner fills in: test and reason, df, SE, t, and one sentence on assumptions. Answers: t, df 11, SE = 0.160, t = -2.37; random, independent, roughly symmetric with no outlier. Time: read 0.5, choose and df 0.5, SE and t 1.5, assumption sentence 0.5, compare 1.0 = 4.0.

**Independent challenge (combines z/t choice, SE and statistic, assumptions).** A dosing pump is set to 25.0 mL. Thousands of doses logged over past months, with the same pump, fluid and measuring method, give a standard deviation of 0.30 mL, and nothing has been changed since. Today an engineer measures 25 doses picked at random times across the shift: mean 25.14 mL, sample SD 0.34 mL; a histogram of the 25 is roughly symmetric with no outliers; successive logged doses have shown no drift or carry-over. Goal: "Decide whether and how you can measure the evidence that the mean dose is off target." Ask for three answers, each with a one-sentence reason: which statistic, its value, and whether it can be trusted. No steps, formulas, hints or labels beyond that.

Solution: z, since sigma is established for this unchanged process; SE = 0.30 / 5 = 0.06; z = 2.33; random timing, independence and shape support it. Self-check (three points): used the long-run sigma rather than 0.34, and said why (t = 2.06 with df 24 is defensible only with a stated reason to doubt that the old sigma still applies); divided by sigma / sqrt(25); judged the assumptions from specific facts in the situation. No p-value or reject decision is asked.

| Challenge step | Minutes |
|---|---|
| Read the situation | 0.75 |
| Decide which spread and which statistic, write the reason | 1.25 |
| Compute SE and the statistic | 1.0 |
| Check assumptions against the facts, write the judgement | 1.5 |
| Compare with the solution and self-check | 1.5 |
| **Total** | **6.0** |

**Summary prompt.** "Explain to a lab partner what decides between z and t, and what the statistic's value measures." Add one sentence: the next lesson turns the statistic into a p-value and a conclusion.

## 5. Visible words

Range for 30 minutes: floor 0.6 x 150 x 30 = 2,700; ceiling 6,750.

| Text | Words |
|---|---|
| Timed text: opening 75, warm-up prompt 40, S1 150, S2 270, S3 270, check stems 190, worked example and code 250, faded stem 100, challenge 100, summary 55 | 1,500 |
| Meta line, mission box, contents list, headings and labels | 135 |
| Figure labels and captions | 100 |
| Warm-up answer | 50 |
| Folded answers for the three checks (80, 80, 90) | 250 |
| Faded solution | 160 |
| Challenge solution and self-check | 290 |
| Go further and closing | 140 |
| **Base estimate** | **about 2,625** |

The base is a little under the floor. Close the gap only with:

- +120 words: in the three folded check answers (40 each), explain why each wrong option is wrong. The counter ignores `data-why` attributes, so this also serves readers without scripts or on paper.
- +40 words: in the faded solution, the reason for each step.
- +40 words: in the challenge solution, why the z choice depends on the process being unchanged, and when t would be defensible.

Planned total: **about 2,825 words**. Do not add to the timed text or Go further to raise the count.

## Risks

- S3 is the densest section: four assumptions and their remedies in 3 minutes. Keep the remedies in the table and do not repeat them in prose.
- The slack is only 0.5 minute. A learner slow at calculator work may overrun on the faded task or challenge. If the writer must add anything to timed text, cut an equal amount, starting with the `ttest_1samp` mention.
- The Python block assumes the learner reads it, not runs it. Running it is optional and untimed.
