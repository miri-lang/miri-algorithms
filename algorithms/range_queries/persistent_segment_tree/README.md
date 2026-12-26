# Persistent segment tree in Miri

Write a type `PersistentSegmentTree` that keeps every version of a list of
integers after each point update, and answers range sums on any version. It
is a persistent segment tree: an update copies only the O(log n) nodes on the
path to the changed position and shares every other node with the previous
version, so an old version stays valid and cheap to keep.

A version is identified by the index of its root node. Version 0 is the
all-zero list, whatever its length.

- `PersistentSegmentTree(size)` creates the all-zero version over `size`
  positions. `size` must not be negative.
- `length()` returns the number of positions.
- `node_count()` returns the number of nodes created so far, counting the
  empty node.
- `update(root, index, value)` returns the root of the version equal to `root`
  with the value at `index` replaced by `value`. `root` itself does not change.
  Indices are 0-based and must lie below the length; an index outside that range
  stops the program.
- `range_sum(root, low, high)` returns the sum of the values from index `low` up
  to, but not including, index `high` in version `root`, as `Some(sum)`. Ranges
  are half-open, and an empty range sums to zero. A range that does not lie
  within the positions has no sum: the answer is `None`.
- `position_reaching(earlier, later, target)` returns the smallest position `p`
  such that the values of `later` minus those of `earlier` add up to at least
  `target` over positions 0 to `p`, or `None` when they add up to less than
  `target` in all. It requires non-negative counts, as the k-th query below uses.

Then write `RangeKthSmallest(items)`, which uses the tree to answer order
statistics on a list:

- `kth_smallest(low, high, k)` returns the value that is `k` places above the
  smallest among the elements from index `low` up to, but not including, index
  `high`: `k` is 0-based, so `k` = 0 gives the minimum and `k` = `high` - `low`
  - 1 the maximum. Equal values count as separate elements. The answer is
  `None` when the range does not lie within the list or is empty, or when `k`
  is not a place in the range.

Build `RangeKthSmallest` in O(n log n) time and answer each query in O(log n)
time. Lists may be empty and may hold negative numbers, zero and repeated
values; the list passed in is left as it was.

---

Solution: [`persistent_segment_tree.mi`](persistent_segment_tree.mi) · Tests: [`persistent_segment_tree_test.mi`](persistent_segment_tree_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
