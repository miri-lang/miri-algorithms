# Merge sort in Miri

Write `merge_sort(items)`, which returns the elements of a list in ascending
order using top-down merge sort, and the helper it is built on,
`merge(left, right)`, which combines two ascending lists into one.

- Both work for any element type that can be compared with `<`.
- The caller's lists are left as they were.
- The sort is stable: when two elements compare equal, the one that came
  first in the input comes first in the output.
- The running time is O(n log n) whatever the input order.

---

Solution: [`merge_sort.mi`](merge_sort.mi) · Tests: [`merge_sort_test.mi`](merge_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
