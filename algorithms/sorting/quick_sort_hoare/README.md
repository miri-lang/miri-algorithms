# Quicksort with Hoare partition in Miri

Quicksort with Hoare partition, from the scheme published by Tony Hoare, sorts
a list by choosing a pivot value and moving two scanners toward each other:
one from the left stops at an element that is not smaller than the pivot, one
from the right stops at an element that is not larger, and the two elements
are swapped. The scanners meet at a point that splits the range into two
parts to be sorted the same way.

Write `quick_sort_hoare(items)`, which returns the elements of a list in
ascending order using quicksort with Hoare partition. The pivot for each range
is the median of its first, middle and last elements, so sorted and reversed
input does not make the sort slow.

- It works for any element type that can be compared with `<` and `>`:
  numbers, strings, and so on.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- The sort takes O(n log n) comparisons on average, and O(n^2) in the worst
  case. Equal elements split evenly, so a list of many equal elements is fast.
- The sort is not stable: elements that compare equal may leave their original
  order.
- An empty list and a single-element list are returned unchanged.

---

Solution: [`quick_sort_hoare.mi`](quick_sort_hoare.mi) · Tests: [`quick_sort_hoare_test.mi`](quick_sort_hoare_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
