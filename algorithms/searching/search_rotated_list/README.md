# Search in a rotated sorted list in Miri

Write `search_rotated_list(items, target)`. The list was in ascending order
and then rotated: some number of elements were moved, in order, from its end
to its front, so `[0, 1, 2, 4, 5, 6, 7]` may arrive as `[4, 5, 6, 7, 0, 1, 2]`.
The amount of rotation is not given and may be zero. Its elements are
distinct.

Return the index of `target` in the list as given, or `None` when the list
does not hold it. An empty list holds nothing. The function works for any
element type that can be compared, makes O(log n) comparisons and uses
constant extra space; finding the rotation by a scan first is too slow. The
list passed in is left as it was.

---

Solution: [`search_rotated_list.mi`](search_rotated_list.mi) · Tests: [`search_rotated_list_test.mi`](search_rotated_list_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
