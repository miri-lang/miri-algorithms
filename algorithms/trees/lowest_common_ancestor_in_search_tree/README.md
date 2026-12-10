# Lowest common ancestor in a binary search tree in Miri

Finding the lowest common ancestor of two keys in a binary search tree. The
tree is a persistent value: `Tree<T>` is either empty or a node holding a key,
a left subtree of smaller keys and a right subtree of larger keys, and it is
only read, never changed. It works for any key type that can be compared. The
lowest common ancestor is also called the nearest common ancestor.

- `insert(tree, key)` returns a tree that also holds `key`; a key already
  present is not added twice.
- `contains(tree, key)` returns whether the tree holds `key`.
- `lowest_common_ancestor(tree, first, second)` returns the deepest key that is
  an ancestor of both, where a key counts as its own ancestor. The answer does
  not depend on the order of the two keys.
- The result is `None` when either key is not in the tree, and for the empty
  tree.

When one key is an ancestor of the other, that key is the answer. Otherwise
the answer is the first node on the way down from the root at which the two
keys lie on different sides, or at which one of them is the node itself. No
balancing is required: the search takes time proportional to the height of the
tree.

---

Solution: [`lowest_common_ancestor_in_search_tree.mi`](lowest_common_ancestor_in_search_tree.mi) · Tests: [`lowest_common_ancestor_in_search_tree_test.mi`](lowest_common_ancestor_in_search_tree_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
