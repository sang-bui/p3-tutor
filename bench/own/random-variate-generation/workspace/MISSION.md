# Mission

## Why

I want to implement and evaluate random variate generation algorithms for simulation experiments. I am studying computer science and I am comfortable programming in Python, so I want to understand how a program can turn the uniform random numbers it has into samples from the distributions an experiment needs.

## Success looks like

- I can generate discrete random variates by inversion and avoid the usual off-by-one and comparison mistakes.
- I can generate continuous random variates from a CDF by solving F(X) = U.
- I can apply acceptance-rejection sampling when inversion is not convenient.
- I can compare these methods in terms of correctness, efficiency and when each one applies.

## Constraints

- I understand introductory probability, PDFs and CDFs, but I have little experience generating variates from uniform random numbers.
- I learn best from small examples I can run in Python and check against the probabilities.
- I want to understand why each method gives the right distribution, not only the formula.

## Out of scope

- Methods for generating dependent or multivariate random vectors.
- Markov chain Monte Carlo.
- How pseudo-random number generators produce uniform numbers.
