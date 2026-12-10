# Treap in Miri

Write a treap, a binary search tree whose nodes also carry a priority, so
that the tree stays shallow. The name joins "tree" and "heap". A treap is
ordered by its keys like a binary search tree, and ordered by its priorities
like a heap: no node has a higher priority than its parent. When the
priorities are random, the tree is shallow in expectation, however the keys
arrive.

The caller supplies each key's priority when the key is inserted, and the key
keeps it. The priorities are not generated inside the algorithm, so the same
keys with the same priorities always give the same tree. A tree is either
empty or a node holding a key, its priority, a left subtree of smaller keys
and a right subtree of larger ones.

- `insert(tree, key, priority)` returns a tree that also holds `key` with
  `priority`. A key already present is not added again, and keeps the priority
  it has.
- `delete(tree, key)` returns a tree without `key`. A key that is absent
  leaves the tree unchanged.
- `contains(tree, key)` returns whether the tree holds `key`.
- `in_order(tree)` returns the keys in ascending order.
- `height(tree)` returns the number of nodes on the longest path from the
  root down, 0 for an empty tree.
- `is_valid(tree)` returns whether the keys are in ascending order and no node
  has a priority higher than its parent's. It is meant for checking a tree in
  tests.

The tree passed to each function is left as it was. Insert and delete take
time logarithmic in the number of keys when the priorities are random, and
linear in the worst case, when they are not.

---

Solution: [`treap.mi`](treap.mi) · Tests: [`treap_test.mi`](treap_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
