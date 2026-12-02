# Binary search tree

Write a binary search tree as a persistent value: `Tree<T>` is either empty
or a node holding a key, a left subtree of smaller keys and a right subtree
of larger keys. It works for any key type that can be compared.

- `insert(tree, key)` returns a tree that also holds `key`. The tree passed
  in is left as it was, and a key already present is not added twice.
- `contains(tree, key)` returns whether the tree holds `key`.
- `size(tree)` returns the number of keys, and `height(tree)` the number of
  nodes on the longest path from the root down (0 for an empty tree).
- `in_order(tree)` returns the keys in ascending order, in O(n).

No balancing is required: `insert` and `contains` take time proportional to
the height of the tree.
