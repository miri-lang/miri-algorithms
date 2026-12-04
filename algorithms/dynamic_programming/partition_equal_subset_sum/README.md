# Partition equal subset sum in Miri

Write `partition_equal_subset_sum(items)`, which splits a list of numbers into
two halves whose sums are equal, and returns the two halves. The problem is
also called the partition problem, or splitting a list into two equal-sum
subsets.

- Return a `Partition` holding `first` and `second`, every item of `items` in
  exactly one of them and each half keeping the order of `items`, or `None`
  when no such split exists. When several splits exist, any one of them may
  be returned.
- Every item is zero or more; equal items are separate items, so `[7, 7]`
  splits into `[7]` and `[7]`.
- An odd total can never be split. An empty list splits into two empty halves.
- Use dynamic programming in O(n * s) time for n items adding up to s, and
  keep only one row of the table: O(s) space for it, while still returning
  the halves.
- The list passed in is left as it was.

---

Solution: [`partition_equal_subset_sum.mi`](partition_equal_subset_sum.mi) · Tests: [`partition_equal_subset_sum_test.mi`](partition_equal_subset_sum_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
