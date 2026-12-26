# Segment tree for range sums in Miri

Write a type `SumSegmentTree` that holds a list of integers and answers
range-sum queries while single elements change. It is a segment tree (also
called a range-sum tree), built bottom-up in a list rather than from linked
nodes.

- `SumSegmentTree(items)` builds the tree from `items` in O(n) time. The list
  passed in is left as it was.
- `length()` returns the number of elements.
- `set(index, value)` replaces the element at `index`. Indices are 0-based and
  must lie below the length; an index outside that range stops the program.
- `range_sum(low, high)` returns the sum of the elements from index `low` up
  to, but not including, index `high`, as `Some(sum)`. Ranges are half-open,
  so an empty range (`low` equal to `high`) sums to zero. A range that does not
  lie within the list (`low` below zero, `high` above the length, or `low`
  greater than `high`) has no sum: the answer is `None`.

The list may be empty, may have any length rather than only a power of two,
and may hold negative numbers and zero.

Each `set` and each `range_sum` takes O(log n) time; building takes O(n) time
and the structure uses O(n) space.

---

Solution: [`segment_tree_sum.mi`](segment_tree_sum.mi) · Tests: [`segment_tree_sum_test.mi`](segment_tree_sum_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
