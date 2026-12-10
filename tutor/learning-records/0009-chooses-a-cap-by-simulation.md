# Chooses a sample size cap by simulation

The learner wrote a capped SPRT simulator in Python (10% vs 20%), reported power 0.7358 at cap 100 and 0.8062 at cap 2000, then searched caps in steps of 25 and found 150 (power 0.7892) as the smallest meeting a 0.78 target.

**Evidence:** code and reported outputs in chat on 2026-12-09; each step followed a tutor question that set it up.

**Implications:** Still open: what to conclude from an inconclusive run at the cap (asked, not answered), checking Type I error under the cap by simulation, and adjusting boundaries to recover power.
