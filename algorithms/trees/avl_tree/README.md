# AVL tree in Miri

Write an AVL tree: a binary search tree that rebalances itself, so that its
height stays small however the keys arrive. It is named after its inventors,
Adelson-Velsky and Landis. In an AVL tree the two subtrees of every node
differ in height by at most one. A tree is either empty or a node holding a
key, a left subtree of smaller keys and a right subtree of larger ones, and
each node also knows its height.

- `insert(tree, key)` returns a tree that also holds `key`, rebalanced by
  rotations where needed. The tree passed in is left as it was, and a key
  already present is not added twice.
- `delete(tree, key)` returns a tree without `key`. A key that is absent
  leaves the tree unchanged.
- `contains(tree, key)` returns whether the tree holds `key`.
- `height(tree)` returns the number of nodes on the longest path from the
  root down, 0 for an empty tree.
- `in_order(tree)` returns the keys in ascending order.
- `is_balanced(tree)` returns whether the tree is a valid AVL tree: its keys
  are in ascending order, each stored height is right, and no node's subtrees
  differ in height by more than one. It is meant for checking the tree in
  tests.

An AVL tree of n keys has a height of at most about 1.44 log2(n), so `insert`,
`delete` and `contains` take time logarithmic in the number of keys.

---

Solution: [`avl_tree.mi`](avl_tree.mi) · Tests: [`avl_tree_test.mi`](avl_tree_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
