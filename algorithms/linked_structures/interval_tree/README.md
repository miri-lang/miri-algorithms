# Interval tree in Miri

Write an interval tree: a set of closed intervals of numbers or words, such as
the spans `[3, 6]` or `["apple", "cherry"]`, that answers which intervals
overlap a query interval. Two closed intervals overlap when each starts no
later than the other ends, so intervals that only share an endpoint overlap
too. The intervals are kept in order by low end, then high end, in a balanced
search tree, and every node also records the largest high end in its subtree.
That lets a search skip any subtree whose intervals all end before the query
begins, and stop going right once every interval there starts after the query
ends. The balancing is that of an AVL tree. It changes in place: one
`IntervalTree` object owns its nodes, and its operations rotate and update them
where they stand. This is the augmented-tree construction of Cormen,
Leiserson, Rivest and Stein.

- `IntervalTree()` creates an empty tree.
- `Interval(low, high)` makes a closed interval. Its low end must not be above
  its high end: an interval that is not one stops the program, and so does a
  query that is not one.
- `insert(interval)` adds `interval` and returns `true`. An interval the tree
  already holds is not added twice: the call returns `false` and changes
  nothing.
- `remove(interval)` takes out an interval the tree holds and returns `true`, or
  returns `false` and changes nothing when it is absent.
- `contains(interval)` returns whether the tree holds exactly that interval.
- `length()` returns the number of intervals.
- `any_overlap(query)` returns one interval that overlaps `query`, or `None`
  when no interval does.
- `all_overlaps(query)` returns every interval that overlaps `query`, in the
  tree's order.
- `in_order()` returns the intervals in order: by low end, then high end.
- `is_valid()` returns whether the tree is well formed: its intervals are in
  strictly increasing order, every child points back at its parent, each stored
  highest end is the true one for its subtree, each stored balance is the real
  height difference of the node's subtrees, and the count matches. It is meant
  for checking the tree in tests.

`insert`, `remove` and `any_overlap` take time logarithmic in the number of
intervals. `all_overlaps` takes time logarithmic in that number plus the number
of intervals it returns.

---

Solution: [`interval_tree.mi`](interval_tree.mi) · Tests: [`interval_tree_test.mi`](interval_tree_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
