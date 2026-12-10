# Notes

## What the learner knows (self-reported, 2026-12-05)
- Has taken mathematical statistics and advanced statistical modeling.
- Familiar with hypothesis testing, distributions, likelihood functions, p-values, Type I and II errors.
- New to sequential hypothesis testing.
- Wants: intuition, mathematics, and how to apply it.

## Objectives
- O1: understand the intuition and mathematics of sequential hypothesis testing and apply it (introductory).

## Taught
- lessons/0001-sequential-testing-sprt.html (Wald SPRT, Bernoulli data). Challenge answered correctly (see learning record 0001).
- Liked the canary release example.
- Asked (2026-12-05) for the expected sample size derivation (Wald's identity, in progress) and whether the 14% depends on look timing.
- Estimated the healthy canary's expected sample size correctly (80.7). Discussing overshoot effects (exact: 85.1 under H0, 71.0 vs approx 57.5 under H1).
- Quiz 0001, submission s1 (2026-12-05): 5 of 5 correct, no misconceptions.

## Session 2026-12-09
Shown:
- Recalled why peeking inflates Type I error (record 0007).
- With guiding questions, derived the SPRT bound P(reject | H0) <= P(reject | H1)/16, giving 1/16 in the worst case and 0.05 at 80% power; noted overshoot moves actual power (record 0008).
- Wrote a correct capped-SPRT simulator (10% vs 20%) and chose a cap by simulation (record 0009). Reported power: 0.7358 at cap 100, 0.7892 at cap 150, 0.8062 at cap 2000.

Open gaps at that point: see the final summary below for what is still open.

## Session 2026-12-09 (follow-up)
- Asked for a short, focused session: estimating Type I error and power by simulation, and how moving the boundaries changes them.
- Explained both. They got Type I error 0.038 at cap 150, then b = 2.55 gave 4.812% and power 80.049% (record 0010). Asked for the standard error of the power estimate.
- The inconclusive-at-cap question (S = 1.9 at user 150) is still open.
- Computed the power estimate's standard error correctly and judged the margin inconclusive (record 0011). Session wrapped up.

## Final summary (2026-12-09)
The learner called this their final learning session.

Covered in the follow-up session:
- Type I error = rejection rate simulated at p = 0.10; power = rejection rate simulated at p = 0.20 (explained, with code).
- How moving either boundary changes both (explained in a table).
- Learner ran a = -1.558, b = 2.773, cap 150: Type I error 0.03842.
- Learner chose b = 2.55 and reported Type I error 4.812%, power 80.049% (record 0010).
- Learner computed the power estimate's SE (0.001264, n = 100,000) and judged the margin inconclusive (record 0011).

Remaining gaps (not yet shown, no misconception observed):
- What to conclude when a run hits the cap between the boundaries (S = 1.9 at user 150, teammate wants to ship). Asked twice, never answered.
- b = 2.55 not yet confirmed on a new seed with more runs, so power >= 80% is not established.
- Effect of moving the lower boundary a: explained, never tried.
- Behaviour when the true rate is between 10% and 20% under a cap: not discussed.

If they return, start with the inconclusive-at-cap question.
