# Quicksort in Miri

Quicksort, also called partition-exchange sort, sorts a list by choosing a
pivot element, moving every smaller element before it and every larger one
after it, and then sorting the two sides the same way.

Write `quick_sort(items)`, which returns the elements of a list in ascending
order using quicksort. The pivot for each range is its last element, and the
partition is Lomuto's: one pass from left to right moves every element smaller
than the pivot behind a boundary, and the pivot is then placed at the
boundary.

- It works for any element type that can be compared with `<` and `>`:
  numbers, strings, and so on.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- The sort takes O(n log n) comparisons on average. It takes O(n^2) when every
  pivot is the largest or the smallest element of its range, which happens with
  input that is already sorted and with many equal elements.
- The sort is not stable: elements that compare equal may leave their original
  order.
- An empty list and a single-element list are returned unchanged.

---

Solution: [`quick_sort.mi`](quick_sort.mi) · Tests: [`quick_sort_test.mi`](quick_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
