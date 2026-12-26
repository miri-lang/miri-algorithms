# Descriptive statistics in Miri

Descriptive statistics summarise a list of numbers: where its middle lies, how
spread out it is, and what its extremes are. The mean is the average; the
median is the middle value, which is not moved by a few extreme ones; the
modes are the most frequent values; the variance and the standard deviation
measure the spread around the mean. These are the first numbers computed for
any data set.

Write these functions for the Miri programming language, a statically typed,
natively compiled programming language with first-class GPU programming. Each
takes a list of floats and returns a `float?`, which is `None` when the list is
empty.

- `mean(values)` is the sum divided by the count.
- `median(values)` is the middle value of the sorted list, or the mean of the
  two middle values when the count is even.
- `modes(values)` returns a list of floats: every value that occurs most often,
  in ascending order. When every value occurs once, all of them are modes.
  Unlike the others it returns `[float]?`.
- `population_variance(values)` is the mean squared deviation from the mean.
- `sample_variance(values)` is the sum of squared deviations divided by one
  less than the count, which estimates the variance of a population from a
  sample. It is `None` for fewer than two values, since one value has no spread
  to estimate.
- `population_standard_deviation(values)` and `sample_standard_deviation(values)`
  are the square roots of the two variances.
- `minimum(values)` and `maximum(values)` are the smallest and largest values.

Compute the mean and the variances in one pass with Welford's online
algorithm. It keeps a running mean and the sum of squared deviations from it,
and each value adjusts both by a correction that depends on how far the value is
from the mean. This avoids subtracting one large sum of squares from another,
which loses digits when the values are far from zero. The median and the modes
sort a copy of the list. No function changes the list it is given.

The summary of the integers `1` to `1000` has mean `500.5`, median `500.5`,
population variance `83333.25`, and every value as a mode. The median and modes
sort a copy, and take O(n log n) time; the mean and variances take O(n) time.

---

Solution: [`descriptive_statistics.mi`](descriptive_statistics.mi) · Tests: [`descriptive_statistics_test.mi`](descriptive_statistics_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
