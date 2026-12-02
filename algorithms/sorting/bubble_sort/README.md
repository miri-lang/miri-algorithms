# Bubble sort in Miri

Write `bubble_sort(items)`, which returns the elements of a list in ascending
order using bubble sort: repeated sweeps that swap neighbouring elements when
they are out of order.

- It works for any element type that can be compared with `<` and `>`:
  numbers, strings, and types that define their own ordering.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- The sort stops as soon as a sweep makes no swap, so a list that is already
  sorted costs a single pass of O(n) comparisons. Otherwise it is O(n^2).
- The sort is stable: elements that compare equal keep their relative order.
- An empty list and a single-element list are returned unchanged.

---

Solution: [`bubble_sort.mi`](bubble_sort.mi) · Tests: [`bubble_sort_test.mi`](bubble_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
