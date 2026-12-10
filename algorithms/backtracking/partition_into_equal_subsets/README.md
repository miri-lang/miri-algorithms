# Partition into k equal subsets in Miri

Write `partition_into_equal_subsets(numbers, k)`, which splits a list of
numbers into `k` groups whose sums are all equal, or reports that no such
split exists. The problem is also called the k-partition problem; for k = 2
it is the partition problem.

- Every number goes into exactly one group. Return the groups as
  `Some(groups)`, a list of `k` lists, or `None` when no split exists: when
  `k` does not divide the total, when a number is larger than the total
  divided by `k`, or when the numbers simply cannot be arranged.
- Search by backtracking: take the numbers from the largest down, put each
  into the first group it fits without passing the share, and undo the
  choice when the numbers after it cannot be placed. Never try a number in a
  group whose sum so far equals that of the group before it. Return the
  first split this search finds: each group lists its numbers from the
  largest down, and the groups are ordered by their largest numbers, from
  the largest down, with any empty groups last.
  `partition_into_equal_subsets([4, 3, 2, 3, 5, 2, 1], 4)` is
  `Some([[5], [4, 1], [3, 2], [3, 2]])`.
- The empty list splits into `k` empty groups.
- `k` must be positive and no number may be negative; anything else stops
  the program.
- The worst case is exponential, O(k^n) for n numbers; leave the caller's
  list unchanged.

---

Solution: [`partition_into_equal_subsets.mi`](partition_into_equal_subsets.mi) · Tests: [`partition_into_equal_subsets_test.mi`](partition_into_equal_subsets_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
