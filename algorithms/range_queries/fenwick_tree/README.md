# Fenwick tree in Miri

Write `FenwickTree`, a list of integers that keeps running sums so that the sum
of any range can be read and any value changed in logarithmic time. The
structure is also called a binary indexed tree.

- `FenwickTree(values)` builds the tree from a list of integers in O(n) time.
  The list passed in is left as it was.
- `length()` returns the number of values held.
- `add(index, delta)` adds `delta` to the value at `index`, in O(log n).
- `prefix_sum(end)` returns the sum of the values at indices 0 up to, but not
  including, `end`, in O(log n). `prefix_sum(0)` is 0.
- `range_sum(low, high)` returns the sum of the values at indices `low` up to,
  but not including, `high`, in O(log n). Ranges are half-open, so an empty
  range sums to 0.

Indices count from 0. An index outside the list, or a range that does not lie
inside it, stops the program. Values may be zero or negative.

---

Solution: [`fenwick_tree.mi`](fenwick_tree.mi) · Tests: [`fenwick_tree_test.mi`](fenwick_tree_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
