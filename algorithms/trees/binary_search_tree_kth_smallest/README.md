# K-th smallest key in a binary search tree in Miri

Finding the key with a given rank in a binary search tree, where the rank
counts from 1 for the smallest key. The tree is a persistent value: `Tree<T>`
is either empty or a node holding a key, a left subtree of smaller keys and a
right subtree of larger keys, and it is never changed in place. It works for
any key type that can be compared. The rank is also called the order statistic.

- `insert(tree, key)` returns a tree that also holds `key`; a key already
  present is not added twice, so duplicates take one rank only.
- `kth_smallest(tree, rank)` returns the key of that rank, or `None` when
  `rank` is below 1 or above the number of keys. An empty tree has no key of
  any rank.

The walk visits the keys in ascending order and stops at the wanted rank, so
it takes time proportional to the rank plus the height of the tree, not to the
number of keys in the tree. No balancing is required.

---

Solution: [`binary_search_tree_kth_smallest.mi`](binary_search_tree_kth_smallest.mi) · Tests: [`binary_search_tree_kth_smallest_test.mi`](binary_search_tree_kth_smallest_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
