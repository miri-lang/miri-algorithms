# Insertion sort in Miri

Write `insertion_sort(items)`, which returns the elements of a list in
ascending order using insertion sort.

- It works for any element type that can be compared with `<` and `>`:
  numbers, strings, and so on.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- The sort is stable: elements that compare equal keep their relative order.
- An empty list and a single-element list are returned unchanged.

---

Solution: [`insertion_sort.mi`](insertion_sort.mi) · Tests: [`insertion_sort_test.mi`](insertion_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
