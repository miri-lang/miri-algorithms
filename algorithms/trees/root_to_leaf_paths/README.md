# Root-to-leaf paths in Miri

A binary tree is either empty or a node holding a key, a left subtree and a
right subtree. A leaf is a node with no children. The path from the root to a
leaf lists the keys met on the way down, root first. Two questions are asked
about these paths, often in the form of a path-sum problem.

- `root_to_leaf_paths(tree)` returns every such path, from the leftmost leaf to
  the rightmost. An empty tree has no paths, and a single node has one path of
  one key.
- `paths_with_sum(tree, target)`, for a tree of ints, returns the paths whose
  keys add up to `target`, in the same order. Keys may be negative.
- `has_path_with_sum(tree, target)` returns whether any such path exists.

Each path is built from the keys above it, and a node's children do not change
the path it was given. Building the paths takes O(n h) time for a tree of n
nodes and height h, since each node copies the path above it, and the paths
returned hold no more keys than that.

---

Solution: [`root_to_leaf_paths.mi`](root_to_leaf_paths.mi) · Tests: [`root_to_leaf_paths_test.mi`](root_to_leaf_paths_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
