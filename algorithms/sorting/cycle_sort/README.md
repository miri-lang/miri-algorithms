# Cycle sort in Miri

Cycle sort is an in-place sorting method that writes each element to its final
place as few times as possible. Write `cycle_sort(items)`, which returns the
elements of a list in ascending order using it, and
`cycle_sort_with_writes(items)`, which returns the same sorted elements
together with the number of writes the sort made.

- `cycle_sort_with_writes` returns a `CycleSortResult`, a struct with the field
  `sorted` holding the sorted list and the field `writes` holding the number of
  writes.
- A write is a store of one element into one slot of the list. With distinct
  elements, every element that starts out of place is written exactly once, so
  `writes` is the number of elements not already in their final place. No sort
  that writes in place can make fewer writes.
- It works for any element type that can be compared with `<` and `>`:
  numbers, strings, and types that define their own ordering.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- The sort is not stable: equal elements may trade places.
- The running time is O(n^2) comparisons. A list that is already sorted makes
  no writes.
- An empty list and a single-element list are returned unchanged, with no
  writes.

---

Solution: [`cycle_sort.mi`](cycle_sort.mi) · Tests: [`cycle_sort_test.mi`](cycle_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
