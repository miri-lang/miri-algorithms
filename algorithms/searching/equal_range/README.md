# Equal range in Miri

Write `equal_range(items, target)` over a list that is already in ascending
order. It returns the first and the last index of the elements equal to
`target`, both inclusive, as a pair; this is also called finding the first and
last position of an element in a sorted array. When the list does not hold
`target` it returns `None`.

The function works for any element type that can be compared. An empty list
holds nothing; a value held once starts and ends at the same index. It makes
O(log n) comparisons however long the run of equal elements is, uses constant
extra space, and computes its midpoints without overflowing on a very long
list. The list passed in is left as it was.

---

Solution: [`equal_range.mi`](equal_range.mi) · Tests: [`equal_range_test.mi`](equal_range_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
