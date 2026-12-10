# Range query on a binary search tree in Miri

Finding the keys of a binary search tree that lie in a range, and counting
them, for a persistent tree. `Tree<T>` is either empty or a node holding a key,
a left subtree of smaller keys and a right subtree of larger keys. It works for
any key type that can be compared, and the tree is only read, never changed.
A range query is also called a range search or an interval query.

- `keys_in_range(tree, low, high)` returns the keys that are at least `low` and
  at most `high`, both bounds included, in ascending order. The list is empty
  when no key lies in the range, and when `low` is above `high`.
- `count_in_range(tree, low, high)` returns how many keys lie in the range,
  under the same rules, without building the list.
- The bounds need not be keys of the tree.

A search never enters a subtree that lies wholly outside the range, so only
the paths to the two bounds and the keys inside the range are visited. The
time taken is proportional to the height of the tree plus the number of keys
in the range; no balancing is required.

---

Solution: [`binary_search_tree_range_query.mi`](binary_search_tree_range_query.mi) · Tests: [`binary_search_tree_range_query_test.mi`](binary_search_tree_range_query_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
