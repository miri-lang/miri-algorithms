# Combination sum in Miri

Write `combination_sum(candidates, target)`, which finds every way to reach a
target total by adding up numbers from a list of candidates, where each
candidate may be used any number of times.

- Return every combination whose numbers add up to `target`, as a list of
  lists. Each combination lists its numbers in ascending order, and the
  combinations come in lexicographic order: `combination_sum([2, 3, 6, 7], 7)`
  is `[[2, 2, 3], [7]]`.
- Two combinations that hold the same numbers in a different order are the
  same combination and appear once. A candidate listed more than once counts
  once.
- A target of zero has exactly one combination, the empty one; a negative
  target, or one that cannot be reached, has none.
- Every candidate must be positive; a candidate that is zero or negative
  stops the program.
- Search by backtracking, building each combination in ascending order so
  that no combination is found twice, and stop trying candidates as soon as
  one is larger than what is still missing.
- Leave the caller's list unchanged.

---

Solution: [`combination_sum.mi`](combination_sum.mi) · Tests: [`combination_sum_test.mi`](combination_sum_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
