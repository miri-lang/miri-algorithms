# Selection sort in Miri

Write `selection_sort(items)`, which returns the elements of a list in
ascending order using selection sort: repeatedly find the smallest element that
is not yet in place and swap it into the next slot.

- It works for any element type that can be compared with `<`: numbers,
  strings, and types that define their own ordering.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- The sort is not stable: equal elements may come out in a different order
  from the one they went in.
- The running time is O(n^2) comparisons whatever the input order, with at most
  n - 1 swaps.
- An empty list and a single-element list are returned unchanged.

---

Solution: [`selection_sort.mi`](selection_sort.mi) · Tests: [`selection_sort_test.mi`](selection_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
