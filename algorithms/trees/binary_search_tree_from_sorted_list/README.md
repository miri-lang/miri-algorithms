# Balanced binary search tree from a sorted list in Miri

Building a height-balanced binary search tree from a list of keys already in
ascending order, in linear time. `Tree<T>` is either empty or a node holding a
key, a left subtree of smaller keys and a right subtree of larger keys. It
works for any key type that can be compared, and the list is not changed.
Building a balanced tree this way is also called building it from a sorted
array.

- `tree_from_sorted(keys)` returns a tree holding the keys of `keys`. An empty
  list gives the empty tree. A key repeated in the list is kept once.
- `in_order(tree)` returns the keys in ascending order, and `height(tree)` the
  number of nodes on the longest path from the root down.

The middle key of the list becomes the root, and each half of the list becomes
a subtree built the same way, so the two subtrees of every node differ in
height by at most one. A tree of n distinct keys therefore has the fewest
levels that can hold n nodes. The build takes time proportional to the number
of keys, and the tree is balanced without any rotations.

---

Solution: [`binary_search_tree_from_sorted_list.mi`](binary_search_tree_from_sorted_list.mi) · Tests: [`binary_search_tree_from_sorted_list_test.mi`](binary_search_tree_from_sorted_list_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
