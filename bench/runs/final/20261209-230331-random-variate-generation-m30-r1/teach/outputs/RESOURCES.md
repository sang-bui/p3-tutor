# Random Variate Generation Resources

## Knowledge

- [Brown CSCI 1440: "Sampling from a Probability Distribution"](https://cs.brown.edu/courses/csci1440/lectures/fall-2025/inverse_transform_sampling.pdf)
  Short proof of inverse transform sampling with uniform and exponential examples. Use for: the core argument. Note its "quantile" is defined as 1 - F, the reverse of the usual convention.
- [Wikipedia: Inverse transform sampling](https://en.wikipedia.org/wiki/Inverse_transform_sampling)
  Generalized inverse, U versus 1 - U, limits of the method. Use for: edge cases and when other methods are preferred.
- [Python `random` documentation](https://docs.python.org/3/library/random.html)
  Range of `random.random()` is [0, 1); built-in samplers.
- [CPython `Lib/random.py`](https://github.com/python/cpython/blob/main/Lib/random.py)
  `expovariate` is inversion with `1.0 - random()` to avoid log(0).
- [Python `statistics` documentation](https://docs.python.org/3/library/statistics.html)
  `NormalDist.inv_cdf`. Use for: normal variates by inversion.
- [SciPy `optimize.bisect`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.bisect.html)
  Bisection root finder. Use for: solving F(x) - u = 0 numerically.
- [Devroye, _Non-Uniform Random Variate Generation_](https://www.cs.fsu.edu/~mascagni/Devroye.pdf)
  Standard reference book (seen in search results, not yet read). Use for: numerical inversion, acceptance-rejection.
