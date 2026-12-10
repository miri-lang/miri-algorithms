# Tree traversals in Miri

Also called depth-first traversal. A binary tree is either empty or a node
holding a key, a left subtree and a right subtree. A traversal lists every key
of the tree once, in one of three orders:

- pre-order: a node's key, then its left subtree, then its right subtree;
- in-order: the left subtree, then the node's key, then the right subtree;
- post-order: the left subtree, then the right subtree, then the node's key.

Write each order twice: once by recursion, and once with an explicit stack of
subtrees still to visit, so that a deep tree needs no call depth.

- `pre_order(tree)`, `in_order(tree)` and `post_order(tree)` return the keys in
  the given order, recursively.
- `pre_order_iterative(tree)`, `in_order_iterative(tree)` and
  `post_order_iterative(tree)` return the same lists, with an explicit stack.
- An empty tree gives an empty list, and a single node gives its one key.

The keys play no part in the order: no comparison is made, so the tree need
not be a search tree. Each traversal takes O(n) time for a tree of n nodes,
and O(h) space for its stack or recursion, where h is the height of the tree.

---

Solution: [`tree_traversals.mi`](tree_traversals.mi) · Tests: [`tree_traversals_test.mi`](tree_traversals_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
