# Validating a binary search tree in Miri

Checking whether a binary tree is a binary search tree, in which every key of
a node's left subtree is smaller than the node's key and every key of its right
subtree is larger. `Tree<T>` is either empty or a node holding a key and two
subtrees. It works for any key type that can be compared, and the tree is
only read, never changed.

- `is_search_tree(tree)` returns whether `tree` is a binary search tree. The
  empty tree and a single node are search trees.
- The order is strict: a key equal to a key of its ancestor, or to any key
  that must be on the other side, makes the tree invalid.
- The check is about the whole tree, not only the parent and child of each
  node: a grandchild that is out of order with a higher ancestor breaks it too.

The check visits every node once, so it takes time proportional to the number
of nodes, and the recursion takes space proportional to the height of the tree.

---

Solution: [`binary_search_tree_validate.mi`](binary_search_tree_validate.mi) · Tests: [`binary_search_tree_validate_test.mi`](binary_search_tree_validate_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
