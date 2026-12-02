# Introsort in Miri

Introsort, also called introspective sort, is quicksort that watches its own
recursion depth. When the splitting goes deeper than about 2 log2(n) levels,
it stops quicksort on that range and sorts it with heap sort instead, so no
input makes it slow. Short ranges are finished with insertion sort, which is
the fastest choice for a handful of elements.

Write `intro_sort(items)`, which returns the elements of a list in ascending
order using introsort. Each range is partitioned around its last element.

- It works for any element type that can be compared with `<` and `>`:
  numbers, strings, and so on.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- The sort takes O(n log n) comparisons in every case, including sorted input,
  reversed input and lists of equal elements, which make plain quicksort with
  the same pivot take O(n^2).
- It needs O(log n) storage for the ranges still to be sorted, and O(n) at
  worst beyond the returned list.
- The sort is not stable: elements that compare equal may leave their original
  order.
- An empty list and a single-element list are returned unchanged.

---

Solution: [`intro_sort.mi`](intro_sort.mi) · Tests: [`intro_sort_test.mi`](intro_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
