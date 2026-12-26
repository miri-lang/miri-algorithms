# Red-black tree in place in Miri

Write a red-black tree that changes in place: a binary search tree whose nodes
are coloured red or black, kept shallow by three rules. The root is black, a
red node has only black children, and every path from a node down to an empty
link crosses the same number of black nodes. The rules keep the longest path
at most twice the shortest, however the keys arrive. The method is the one of
Cormen, Leiserson, Rivest and Stein. Unlike a tree that is copied on each
change, one `RedBlackTree` object owns its nodes, and its operations recolour
and rotate them where they stand.

- `RedBlackTree()` creates an empty tree.
- `insert(key)` adds `key` and returns `true`. A key the tree already holds is
  not added twice: the call returns `false` and changes nothing.
- `contains(key)` returns whether the tree holds `key`.
- `remove(key)` takes `key` out and returns `true`, or returns `false` and
  changes nothing when the tree does not hold it.
- `length()` returns the number of keys.
- `height()` returns the number of nodes on the longest path from the root
  down, 0 for an empty tree.
- `in_order()` returns the keys in ascending order.
- `is_valid()` returns whether the tree obeys every rule: its keys are in
  strictly ascending order, every child points back at its parent, the root is
  black, no red node has a red child, and every path to an empty link has the
  same number of black nodes. It is meant for checking the tree in tests.

An empty link counts as black, so no node stands in for it. A tree of n keys
has a height of at most 2 log2(n + 1), so `insert`, `remove` and `contains`
take time logarithmic in the number of keys.

---

Solution: [`red_black_tree_in_place.mi`](red_black_tree_in_place.mi) · Tests: [`red_black_tree_in_place_test.mi`](red_black_tree_in_place_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
