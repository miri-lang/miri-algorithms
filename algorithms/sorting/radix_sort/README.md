# Radix sort in Miri

Radix sort, also called least significant digit radix sort, sorts whole numbers
without comparing them. It sorts by one decimal digit at a time, starting from
the units digit: each pass is a stable counting sort on one digit, so after
the last pass, from the most significant digit, the numbers are in order.

Write `radix_sort(items)`, which returns the elements of a list of `int` in
ascending order using radix sort in base ten.

- Every `int` is accepted, negative numbers and the smallest `int` included.
  Negative numbers are sorted by the digits of their size, and placed before
  the non-negative numbers, in ascending order.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- Equal numbers cannot be told apart, so the stability of each pass is not
  visible in the result.
- The running time is O(n) for n numbers, with a fixed 19 passes, one for each
  decimal digit of the largest `int`. The extra storage is O(n).
- An empty list and a single-element list are returned unchanged.

---

Solution: [`radix_sort.mi`](radix_sort.mi) · Tests: [`radix_sort_test.mi`](radix_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
