# Maximum path sum in Miri

A binary tree is either empty or a node holding a key, a left subtree and a
right subtree. A path joins any two nodes of the tree by the edges between
them: it may pass through the root, or run from one node straight down to
another, and it need not reach a leaf. The sum of a path is the sum of the keys
on it.

`maximum_path_sum(tree)` returns the largest sum over all paths of a tree of
ints, as an optional value.

- An empty tree has no path, so the answer is None.
- A path has at least one node, so a single node is a path: a tree holding only
  negative keys gives its largest key.
- Keys may be negative. A path may stop short of a branch whose sum would
  lower the total.

The answer takes O(n) time for a tree of n nodes, in one pass over the tree,
and O(h) space for the recursion, where h is the height of the tree.

---

Solution: [`maximum_path_sum.mi`](maximum_path_sum.mi) · Tests: [`maximum_path_sum_test.mi`](maximum_path_sum_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
