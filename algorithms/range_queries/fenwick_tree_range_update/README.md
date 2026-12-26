# Range updates with Fenwick trees in Miri

Write two structures that add a value to a whole range of positions at once,
and answer queries in logarithmic time. Both are built on a Fenwick tree (also
called a binary indexed tree) over differences or sums, so each update and
query touches one entry per bit of an index. Positions count from 0, and
ranges are half-open, `[low, high)`: `high` is not part of the range.

Write both as classes in one file.

- `RangeAddPointQuery(length)` creates `length` positions, all zero.
  - `add_to_range(low, high, delta)` adds `delta` to every position in the
    range, in O(log n).
  - `value_at(index)` returns the value at one position, in O(log n).
- `RangeAddRangeSum(length)` creates `length` positions, all zero.
  - `add_to_range(low, high, delta)` adds `delta` to every position in the
    range, in O(log n).
  - `range_sum(low, high)` returns the sum of the values over the range, in
    O(log n). An empty range sums to 0.

An empty range changes nothing. A range that does not lie inside the positions,
with `low` below zero, `high` past the length, or `low` greater than `high`,
stops the program, and so does a `value_at` index outside the positions. The
values may be negative.

---

Solution: [`fenwick_tree_range_update.mi`](fenwick_tree_range_update.mi) · Tests: [`fenwick_tree_range_update_test.mi`](fenwick_tree_range_update_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
