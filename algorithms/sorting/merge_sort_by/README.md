# Merge sort with a comparator in Miri

Write `merge_sort_by(items, compare)`, which returns the elements of a list in
the order that a comparator gives, using top-down merge sort. The comparator is
a function `compare fn(T, T) int` that takes two elements and returns a
negative number when the first belongs before the second, zero when they are
equal, and a positive number when the first belongs after the second. The
result is a new list in that order. The helper `merge_by(left, right, compare)`
merges two lists that are each already in the order, and the sort is built
from it: split the list in half, sort each half, and merge.

- The comparator decides the order, so the element type needs no ordering of
  its own. A comparator can sort descending (`b - a` for numbers), by the
  length of strings (`a.length() - b.length()`), or by a field of a record.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- The sort is stable: when the comparator returns zero for two elements, the one
  that came first in the input comes first in the output. A comparator that
  returns zero for every pair leaves the list as it was.
- The running time is O(n log n) comparisons in every case.
- An empty list and a single-element list are returned unchanged.

---

Solution: [`merge_sort_by.mi`](merge_sort_by.mi) · Tests: [`merge_sort_by_test.mi`](merge_sort_by_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
