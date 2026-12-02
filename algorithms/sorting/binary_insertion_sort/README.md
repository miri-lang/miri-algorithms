# Binary insertion sort in Miri

Write `binary_insertion_sort(items)`, which returns the elements of a list in
ascending order using insertion sort in which each new element's place is
found by binary search rather than by a linear scan.

- It works for any element type that can be compared with `<` and `>`:
  numbers, strings, and types that define their own ordering.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- The sort is stable: an element is placed after every element equal to it, so
  equal elements keep their relative order.
- The search takes O(log n) comparisons per element, so the whole sort makes
  O(n log n) comparisons. Shifting the elements to make room still costs
  O(n^2) moves in the worst case.
- An empty list and a single-element list are returned unchanged.

---

Solution: [`binary_insertion_sort.mi`](binary_insertion_sort.mi) · Tests: [`binary_insertion_sort_test.mi`](binary_insertion_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
