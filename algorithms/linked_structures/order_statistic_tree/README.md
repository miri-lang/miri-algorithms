# Order-statistic tree in Miri

Write an order-statistic tree: a set of distinct keys, kept in search order,
that can answer two questions about position in O(log n). `select(position)`
returns the key at a given position counted from 0, and `rank(key)` returns how
many keys are smaller than a given key, which for a key the tree holds is its
position. Both use a count of the keys beneath each node, which every insert
and removal keeps up to date. The tree is balanced like an AVL tree, so its
height stays logarithmic in the number of keys. It changes in place: one
`OrderStatisticTree` object owns its nodes, and its operations rotate and
update them where they stand.

- `OrderStatisticTree()` creates an empty tree.
- `insert(key)` adds `key` and returns `true`. A key the tree already holds is
  not added twice: the call returns `false` and changes nothing.
- `remove(key)` takes `key` out and returns `true`, or returns `false` and
  changes nothing when the tree does not hold it.
- `contains(key)` returns whether the tree holds `key`.
- `length()` returns the number of keys.
- `select(position)` returns the key at `position`, where 0 is the smallest,
  or `None` when `position` is below 0 or not less than `length()`.
- `rank(key)` returns how many keys are smaller than `key`. It is defined for
  any key, held or not: for an absent key, it is the position it would take.
- `in_order()` returns the keys in ascending order.
- `is_valid()` returns whether the tree is well formed: its keys are in
  strictly ascending order, every child points back at its parent, each stored
  balance is the real height difference of the node's subtrees, and each stored
  count is one more than the counts beneath it. It is meant for checking the
  tree in tests.

`insert`, `remove`, `contains`, `select` and `rank` each take time logarithmic
in the number of keys.

---

Solution: [`order_statistic_tree.mi`](order_statistic_tree.mi) · Tests: [`order_statistic_tree_test.mi`](order_statistic_tree_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
