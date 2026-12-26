# AVL tree in place in Miri

Write an AVL tree that changes in place: a binary search tree that rebalances
itself after every insert and removal, so its height stays logarithmic in the
number of keys however the keys arrive. It is named after its inventors,
Adelson-Velsky and Landis. In an AVL tree the two subtrees of every node differ
in height by at most one. Unlike a tree that is copied on each change, one
`AvlTree` object owns its nodes, and its operations rotate them where they
stand.

- `AvlTree()` creates an empty tree.
- `insert(key)` adds `key` and returns `true`. A key the tree already holds is
  not added twice: the call returns `false` and changes nothing.
- `contains(key)` returns whether the tree holds `key`.
- `remove(key)` takes `key` out and returns `true`, or returns `false` and
  changes nothing when the tree does not hold it.
- `length()` returns the number of keys.
- `height()` returns the number of nodes on the longest path from the root
  down, 0 for an empty tree.
- `in_order()` returns the keys in ascending order.
- `is_valid()` returns whether the tree is well formed: its keys are in
  strictly ascending order, every child points back at its parent, each stored
  balance is the real height difference of the node's two subtrees, and no
  balance is outside -1 to 1. It is meant for checking the tree in tests.

Each node stores its balance factor, the height of its right subtree minus the
height of its left, rather than its height. A tree of n keys has a height of at
most about 1.44 log2(n), so `insert`, `remove` and `contains` take time
logarithmic in the number of keys.

---

Solution: [`avl_tree_in_place.mi`](avl_tree_in_place.mi) · Tests: [`avl_tree_in_place_test.mi`](avl_tree_in_place_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
