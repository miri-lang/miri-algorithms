# Floor and ceiling in a binary search tree in Miri

Finding the smallest and largest keys of a binary search tree, and the floor
and ceiling of a probe key, as a persistent value. `Tree<T>` is either empty
or a node holding a key, a left subtree of smaller keys and a right subtree of
larger keys. It works for any key type that can be compared. Floor and
ceiling are also called predecessor-or-equal and successor-or-equal.

- `insert(tree, key)` returns a tree that also holds `key`; a key already
  present is not added twice.
- `minimum(tree)` returns the smallest key, and `maximum(tree)` the largest.
- `floor(tree, key)` returns the largest key that is at most `key`.
- `ceiling(tree, key)` returns the smallest key that is at least `key`.

Each of the four returns `None` when no key qualifies: `minimum` and
`maximum` of an empty tree, `floor` when every key is larger than `key`, and
`ceiling` when every key is smaller. A key that is present is its own floor
and ceiling. Every operation takes time proportional to the height of the
tree; no balancing is required.

---

Solution: [`binary_search_tree_bounds.mi`](binary_search_tree_bounds.mi) · Tests: [`binary_search_tree_bounds_test.mi`](binary_search_tree_bounds_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
