# American flag sort in Miri

American flag sort, also called in-place most significant digit radix sort,
sorts whole numbers by their decimal digits, starting from the most significant
one, and moves each value straight to its place in the list. Unlike the usual
radix sort it needs no second list: the buckets for one digit are carved out of
the list itself, and the values are swapped into them, following chains of
swaps, until every bucket holds only its own digit.

Write `american_flag_sort(items)`, which returns the elements of a list of
`int` in ascending order using American flag sort in base ten.

- Every `int` is accepted, negative numbers and the smallest `int` included.
  Negative numbers are moved to the front first, then sorted by the digits of
  their size, so that the order comes out as ascending value.
- The sort is not stable: a swap can carry equal values past each other. Equal
  integers cannot be told apart, so the order of equal values does not show in
  the result.
- The caller's list is left as it was: the sort works on a copy, and the sorted
  elements come back in a new list.
- The running time is proportional to the number of digits of the largest
  `int`, 19, times the number of values, and the extra storage is a constant
  number of counters for each of the at most 19 levels of recursion.
- An empty list and a single-element list are returned unchanged.

---

Solution: [`american_flag_sort.mi`](american_flag_sort.mi) · Tests: [`american_flag_sort_test.mi`](american_flag_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
