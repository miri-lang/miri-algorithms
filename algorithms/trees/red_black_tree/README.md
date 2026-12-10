# Red-black tree in Miri

Write a red-black tree, a binary search tree whose nodes are coloured red or
black so that it stays roughly balanced. The tree follows Okasaki's
functional insertion, which keeps the tree as a persistent value. A tree is
either empty or a node holding a colour, a key, a left subtree of smaller keys
and a right subtree of larger ones.

Its colouring obeys three rules: the root is black, no red node has a red
child, and every path from the root down to an empty subtree passes through
the same number of black nodes.

- `insert(tree, key)` returns a tree that also holds `key`, rebalanced after
  the insert. The tree passed in is left as it was, and a key already present
  is not added twice.
- `contains(tree, key)` returns whether the tree holds `key`.
- `in_order(tree)` returns the keys in ascending order.
- `height(tree)` returns the number of nodes on the longest path from the
  root down, 0 for an empty tree.
- `is_valid(tree)` returns whether the tree obeys all three colour rules and
  its keys are in ascending order. It is meant for checking a tree in tests.

A red-black tree of n keys is at most 2 log2(n + 1) high, so `insert` and
`contains` take time logarithmic in the number of keys.

---

Solution: [`red_black_tree.mi`](red_black_tree.mi) · Tests: [`red_black_tree_test.mi`](red_black_tree_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
