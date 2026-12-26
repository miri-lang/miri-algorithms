# Pigeonhole sort in Miri

Pigeonhole sort, also called pigeonhole principle sort, sorts integers that lie
in a narrow range by giving every value in the range its own hole, dropping
each number into the hole for its value, and then emptying the holes in order.
Counting how many numbers are in each hole is the whole of the work.

Write `pigeonhole_sort(items)`, which returns the elements of a list of `int`
in ascending order using pigeonhole sort.

- The range is found from the input: the holes run from the smallest value to
  the largest. The sort is only sensible when that span is small, so a span
  wider than the stated maximum, `MAXIMUM_SPAN`, which is one million values,
  is an error rather than a very large allocation.
- Every `int` is accepted within that span, negative numbers included. The
  span is checked without overflow, so the smallest and largest `int` together
  is an error, not a crash.
- The sort is not observably stable: equal integers cannot be told apart.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- The running time is O(n + r) for n numbers spanning r values, and the extra
  storage is O(r).
- An empty list is returned as an empty list.

---

Solution: [`pigeonhole_sort.mi`](pigeonhole_sort.mi) · Tests: [`pigeonhole_sort_test.mi`](pigeonhole_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
