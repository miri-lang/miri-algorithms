# Rose tree in Miri

Write a rose tree, also called a multiway tree: a tree in which every node
holds a value and any number of child trees, kept in order. A node with no
children is a leaf. A rose tree always has a root, so there is no empty tree.
Each node's children are held in a list, which lets a node have as many of
them as it needs.

- `size(tree)` returns the number of nodes in the tree.
- `depth(tree)` returns the number of nodes on the longest path from the root
  down to a leaf. A single node has depth 1.
- `values(tree)` returns the values in pre-order: each node before its
  children, and the children from first to last.
- `fold(tree, start, step)` combines the values in pre-order into one result.
  `step` takes the result so far and the next value, and returns the new
  result, starting from `start`. The fold works for any value type and any
  result type, so `size` and `values` are both written with it.

The tree passed to each function is left as it was. Each function takes time
linear in the number of nodes, and `depth` uses space proportional to its own
depth.

---

Solution: [`rose_tree.mi`](rose_tree.mi) · Tests: [`rose_tree_test.mi`](rose_tree_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
