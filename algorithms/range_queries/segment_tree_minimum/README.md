# Segment tree for range minimum in Miri

Write a type `MinimumSegmentTree` that holds a list of integers and reports
the smallest element of any range, and where it sits, while single elements
change. It is a segment tree, built bottom-up in a list (the layout is also
called an iterative segment tree).

- `MinimumSegmentTree(items)` builds the tree from `items` in O(n) time. The
  list passed in is left as it was.
- `length()` returns the number of elements.
- `set(index, value)` replaces the element at `index`. Indices are 0-based and
  must lie below the length; an index outside that range stops the program.
- `range_minimum(low, high)` returns `Some((position, value))` for the smallest
  element among the elements from index `low` up to, but not including, index
  `high`: its position in the list and its value. Ranges are half-open. When
  several elements share the smallest value, the leftmost of them is reported.
  An empty range (`low` equal to `high`) has no minimum, and neither does a
  range that does not lie within the list (`low` below zero, `high` above the
  length, or `low` greater than `high`): in both cases the answer is `None`.

The list may be empty, may have any length rather than only a power of two,
and may hold negative numbers and zero.

Each `set` and each `range_minimum` takes O(log n) time; building takes O(n)
time and the structure uses O(n) space.

---

Solution: [`segment_tree_minimum.mi`](segment_tree_minimum.mi) · Tests: [`segment_tree_minimum_test.mi`](segment_tree_minimum_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
