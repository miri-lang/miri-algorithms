# B+ tree in Miri

Write `BPlusTree<K, V>`, an ordered map kept in a B+ tree: a balanced search
tree in which every entry sits in a leaf, the leaves are chained in key order,
and the nodes above them only route a search. Also called a B+ tree index. Keys
are any type that can be compared with `<`, `>` and `==`. Nodes change in place
as entries are added and removed.

- `BPlusTree(order)` creates an empty map whose nodes hold at most
  `order - 1` keys. A node other than the root holds at least half that many.
  An order below three stops the program.
- `insert(key, value)` stores a value under a key. A key the map already holds
  gets its value replaced, and the length does not change.
- `search(key)` returns the value under `key`, or `None` when the key is absent.
- `range(low, high)` returns every entry whose key lies between `low` and
  `high`, both included, in ascending key order. It is empty when `low` is above
  `high` or no key lies between them.
- `delete(key)` removes a key and answers whether the map held it.
- `length()` returns the number of entries, and `height()` the number of
  levels, which is 1 for a tree that is a single leaf and grows only when the
  root splits.
- `is_valid()` answers whether the tree obeys every B+ tree rule: node sizes
  within bounds, keys in order, every leaf at the same depth, and the leaf chain
  holding every key once in ascending order.

`search`, `insert` and `delete` take O(m log_m n) time for an order m and n
entries. A range query takes the same time to find its first leaf, plus one step
for each entry it returns.

---

Solution: [`b_plus_tree.mi`](b_plus_tree.mi) · Tests: [`b_plus_tree_test.mi`](b_plus_tree_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
