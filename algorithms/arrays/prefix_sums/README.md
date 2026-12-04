# Prefix sums in Miri

Write a type `PrefixSums` that answers range-sum queries over a list of
integers in constant time, using a table of prefix sums (also called a
cumulative sum or running total, or a scan).

- `PrefixSums(items)` builds the table from `items` in one pass.
- `range_sum(start, end)` returns the sum of the elements from index `start`
  up to, but not including, index `end`. Ranges are half-open, so
  `range_sum(0, n)` is the sum of a whole list of n elements and
  `range_sum(i, i)` is an empty range whose sum is zero.

A range that does not lie within the list, with `start` below zero, `end`
past the list's length, or `start` greater than `end`, has no sum: the
answer is `None`. The list may be empty and may hold negative numbers and
zero; the list passed in is left as it was.

Building takes O(n) time and space; each query takes O(1).

---

Solution: [`prefix_sums.mi`](prefix_sums.mi) · Tests: [`prefix_sums_test.mi`](prefix_sums_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
