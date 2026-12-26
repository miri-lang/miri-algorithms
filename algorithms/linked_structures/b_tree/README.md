# B-tree in Miri

Write `BTree<K>`, an ordered set of keys kept in a B-tree: a search tree whose
nodes each hold many keys, so that a large set is only a few levels deep. Also
called a balanced multiway search tree. Keys are any type that can be compared
with `<`, `>` and `==`. Nodes change in place as keys are added and removed.

- `BTree(degree)` creates an empty tree of minimum degree `degree`. Every node
  except the root holds at least `degree - 1` keys and at most
  `2 * degree - 1`. A degree below two stops the program.
- `insert(key)` adds a key. A key the tree already holds is left as it is.
- `delete(key)` removes a key and answers whether the tree held it.
- `contains(key)` answers whether a key is held.
- `keys()` returns every key in ascending order.
- `length()` returns the number of keys held, and `height()` the number of
  levels, which is 1 for a tree that is a single leaf and grows only when the
  root splits.
- `is_valid()` answers whether the tree obeys every B-tree rule: key counts
  within bounds, an internal node with one more child than keys, every leaf at
  the same depth, and keys in strictly ascending order.

`contains`, `insert` and `delete` take O(t log_t n) time for a degree t and n keys. Insertion
splits a full node on the way down, so no split has to climb back up the tree.
Deletion raises each node it enters to at least `degree` keys, by borrowing a
key from a sibling or merging with one, so no removal has to climb back up
either.

---

Solution: [`b_tree.mi`](b_tree.mi) · Tests: [`b_tree_test.mi`](b_tree_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
