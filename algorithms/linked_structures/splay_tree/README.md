# Splay tree in Miri

Write a splay tree: a binary search tree that rearranges itself on every
use. It was devised by Sleator and Tarjan. Each lookup, insert or removal
rotates the node it ends on up to the root, so the keys used most often stay
near the top, and no balance is stored. A tree holds a set of distinct keys,
kept in search order, and changes in place: one `SplayTree` object owns its
nodes, and its operations change it.

- `SplayTree()` creates an empty tree.
- `insert(key)` adds `key` and returns `true`. A key the tree already holds is
  not added twice: the call returns `false`.
- `contains(key)` returns whether the tree holds `key`.
- `remove(key)` takes `key` out and returns `true`, or returns `false` and
  changes no keys when the tree does not hold it.
- `length()` returns the number of keys.
- `root_key()` returns the key at the root, or `None` for an empty tree. After
  a successful `contains` or `insert` it is the key just searched for or added.
- `in_order()` returns the keys in ascending order.
- `is_valid()` returns whether the tree is well formed: its keys are in
  strictly ascending order, its length is right, the root has no parent, and
  every child points back at its parent. It is meant for checking the tree in
  tests.

When a key is absent, `contains` and `remove` still move the last node the
search reached to the root, which is what keeps the cost bounded.

A single operation can take time linear in the number of keys, but any run of
m operations on a tree of n keys takes O((m + n) log n) time in total. So
`insert`, `remove` and `contains` cost O(log n) amortised.

---

Solution: [`splay_tree.mi`](splay_tree.mi) · Tests: [`splay_tree_test.mi`](splay_tree_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
