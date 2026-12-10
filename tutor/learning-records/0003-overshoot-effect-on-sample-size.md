# Estimates expected sample size and explains overshoot's effect

The learner computed the healthy canary's no-overshoot expected sample size (80.7) and explained that overshoot distorts the estimate more for the bad release because about 90% of its runs cross the upper boundary, where the large failure step overshoots.

**Evidence:** replies in chat on the canary test; the exact comparison figures were shown before the explanation.

**Implications:** Next: the E[z] = 0 case through Wald's second identity.
