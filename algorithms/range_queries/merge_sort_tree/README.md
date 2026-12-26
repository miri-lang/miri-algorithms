# Merge sort tree in Miri

Also called a merge tree: a segment tree over a list in which every node keeps
the sorted values of the range it covers. Write `MergeSortTree<T>` for it. It
answers how many values in a range are at most a bound, for any bound given
with the query.

- `MergeSortTree<T>(items)` builds the tree over a copy of `items`, in
  O(n log n).
- `count_at_most(low, high, bound)` returns how many of the values at
  positions `low` up to, not including, `high` are at most `bound`, in
  O(log^2 n). The range is half-open: `low` must be at least zero, `high` at
  most the length, and `low` no greater than `high`. Any other range returns
  `None`. An empty range counts zero.

Positions count from zero, and the bound may be absent from the list. The
element type may be any ordered type, such as `int` or `String`.

---

Solution: [`merge_sort_tree.mi`](merge_sort_tree.mi) · Tests: [`merge_sort_tree_test.mi`](merge_sort_tree_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
