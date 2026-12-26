# Segment tree with lazy propagation in Miri

Write a type `LazySegmentTree` that holds a list of integers and supports two
operations on half-open ranges: adding a value to every element of a range,
and summing a range. Both must be fast when the ranges are large, which is
what a segment tree with lazy propagation (also called a lazy segment tree)
provides: an add to a range is recorded at the few tree nodes that cover it
and only passed further down when a later operation needs it.

- `LazySegmentTree(items)` builds the tree from `items` in O(n) time. The
  list passed in is left as it was.
- `length()` returns the number of elements.
- `add(low, high, amount)` adds `amount` to every element from index `low` up
  to, but not including, index `high`. Ranges are half-open and indices are
  0-based. An empty range (`low` equal to `high`) changes nothing. A range
  that does not lie within the list (`low` below zero, `high` above the
  length, or `low` greater than `high`) stops the program.
- `range_sum(low, high)` returns the sum of the elements from index `low` up
  to, but not including, index `high`, as `Some(sum)`, with the adds made so
  far included. An empty range sums to zero. A range that does not lie within
  the list has no sum: the answer is `None`.

The list may be empty, may have any length rather than only a power of two,
and may hold negative numbers, zero and negative amounts.

Each `add` and each `range_sum` takes O(log n) time; building takes O(n) time
and the structure uses O(n) space.

---

Solution: [`segment_tree_lazy.mi`](segment_tree_lazy.mi) · Tests: [`segment_tree_lazy_test.mi`](segment_tree_lazy_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
