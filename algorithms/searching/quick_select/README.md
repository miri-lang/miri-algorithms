# Quickselect in Miri

Write `quick_select(items, k)`, which returns the element that would stand at
index `k` if `items` were sorted in ascending order, without sorting the whole
list. The method is also called Hoare's selection algorithm: partition the
list around a pivot, then continue only in the part that holds position `k`.

- `k` counts from zero: `k` = 0 asks for the smallest element and
  `k` = length - 1 for the largest.
- Equal elements each take a rank of their own, so in `[4, 1, 4]` the
  elements at ranks 1 and 2 are both 4.
- When `k` is negative or not less than the length, including any `k` for an
  empty list, the answer is `None`.
- It works for any element type that can be compared.
- The pivot is chosen without randomness, and input that is already sorted,
  ascending or descending, must not degrade to quadratic time.
- The list passed in is left as it was.

The average cost is O(n) comparisons; the worst case may be O(n^2).

---

Solution: [`quick_select.mi`](quick_select.mi) · Tests: [`quick_select_test.mi`](quick_select_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
