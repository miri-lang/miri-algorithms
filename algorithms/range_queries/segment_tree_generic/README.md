# Generic segment tree in Miri

Write a type `SegmentTree<T>` that holds a list of values and combines any
range of them with an operation, while single elements change. It is a segment
tree over a monoid: the operation is associative and has an identity element.
The operation is passed in as a function, so one tree serves sums, maxima,
greatest common divisors, string concatenation, matrix products and any other
such operation.

- `SegmentTree(items, identity, combine)` builds the tree in O(n) time.
  `combine` takes two values and returns their combination; `identity` is the
  value that changes nothing when combined. The list passed in is left as it
  was.
- `length()` returns the number of elements.
- `set(index, value)` replaces the element at `index`. Indices are 0-based and
  must lie below the length; an index outside that range stops the program.
- `query(low, high)` combines the elements from index `low` up to, but not
  including, index `high`, in index order, and returns `Some(value)`. Ranges
  are half-open. An empty range gives the identity. A range that does not lie
  within the list (`low` below zero, `high` above the length, or `low` greater
  than `high`) has no value: the answer is `None`.

The operation is never assumed to be commutative: `query` must give the same
result as combining the elements one after another from left to right, so
concatenation and matrix products come out in order. The list may be empty or
have any length, not only a power of two.

Each `set` and each `query` applies the operation O(log n) times; building
takes O(n) time and the structure uses O(n) space.

---

Solution: [`segment_tree_generic.mi`](segment_tree_generic.mi) · Tests: [`segment_tree_generic_test.mi`](segment_tree_generic_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
