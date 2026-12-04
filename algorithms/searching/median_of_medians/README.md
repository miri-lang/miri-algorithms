# Median of medians in Miri

Write `kth_smallest(items, k)`, which returns the element that would stand at
index `k` if `items` were sorted in ascending order, in linear time in the
worst case. Use the median-of-medians method, also called the BFPRT
algorithm: cut the list into groups of five, take the median of each group,
select the median of those medians recursively, and use it as the pivot of a
partition; then continue only in the part that holds position `k`.

- `k` counts from zero: `k` = 0 asks for the smallest element and
  `k` = length - 1 for the largest.
- Equal elements each take a rank of their own, and a list made of one value
  repeated must not slow the method down.
- When `k` is negative or not less than the length, including any `k` for an
  empty list, the answer is `None`.
- It works for any element type that can be compared.
- The list passed in is left as it was.

The cost is O(n) comparisons in the worst case, whatever the order of the
input.

---

Solution: [`median_of_medians.mi`](median_of_medians.mi) · Tests: [`median_of_medians_test.mi`](median_of_medians_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
