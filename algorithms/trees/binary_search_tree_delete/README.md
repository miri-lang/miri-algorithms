# Binary search tree deletion in Miri

Deleting a key from a binary search tree, as a persistent value. `Tree<T>` is
either empty or a node holding a key, a left subtree of smaller keys and a
right subtree of larger keys. The tree is never changed in place: deleting a
key returns a new tree, and the tree passed in is left as it was. It works for
any key type that can be compared.

- `insert(tree, key)` returns a tree that also holds `key`; a key already
  present is not added twice.
- `contains(tree, key)` returns whether the tree holds `key`.
- `delete(tree, key)` returns a tree without `key`. A key the tree does not
  hold leaves the tree unchanged, and deleting from an empty tree gives an
  empty tree.
- `in_order(tree)` returns the keys in ascending order, in O(n).

A node with two children is removed by moving up its in-order successor: the
smallest key of its right subtree, which takes the node's place. A node with
one child is replaced by that child. Deletion takes time proportional to the
height of the tree; no balancing is required.

---

Solution: [`binary_search_tree_delete.mi`](binary_search_tree_delete.mi) · Tests: [`binary_search_tree_delete_test.mi`](binary_search_tree_delete_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
