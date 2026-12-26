# Combination rank in Miri

Write `combination_rank(n, chosen)` and `combination_unrank(n, k, rank)`.
The k-element subsets of the values 0 to n − 1 are numbered in lexicographic
order of their elements, taken in ascending order: {0, 1, …, k − 1} has rank 0
and the subset of the largest values comes last, at C(n, k) − 1. The number
of a subset is its combination rank, also called its lexicographic index.
Compute it with binomial coefficients: for each position, count the subsets
that agree with the chosen ones up to that point and take a smaller value
there.

- `combination_rank` takes the universe size `n` and a subset given as strictly
  ascending values, and returns its rank as an optional integer. It is `None`
  when `n` is outside 0 to 66, when the values are not strictly ascending, and
  when a value is outside 0 to n − 1. The empty subset has rank 0.
- `combination_unrank` takes `n`, the subset size `k` and a rank, and returns
  the subset as an optional list of ascending values. It is `None` when `n` is
  outside 0 to 66, when `k` is not between 0 and `n`, and when the rank is not
  between 0 and C(n, k) − 1.
- C(66, 33) = 7219428434016265740 is the largest binomial coefficient that
  fits in an `int` within that range, so every answer for `n` up to 66 is
  exact.
- Neither function changes the list it is given.

The cost is O(n²) time to build the binomial coefficients, then O(n) for each
rank or unrank, and O(n²) space for the table.

---

Solution: [`combination_rank.mi`](combination_rank.mi) · Tests: [`combination_rank_test.mi`](combination_rank_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
