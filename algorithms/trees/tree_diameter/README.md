# Tree diameter in Miri

Also called the longest path in a tree. A binary tree is either empty or a node
holding a key, a left subtree and a right subtree. Two nodes are joined by the
path of edges between them, and the diameter is the number of edges on the
longest such path, over every pair of nodes in the tree.

- `diameter(tree)` returns the diameter as a count of edges. A tree of one
  node has diameter 0, and a node with one child has diameter 1.
- For an empty tree there is no pair of nodes, so `diameter` returns None.
- The longest path can pass through the root, or lie wholly inside one subtree,
  in which case the root is not on it.
- The keys play no part, so the tree need not be a search tree, and the key
  type can be any type.

Compute it in one pass over the tree, in O(n) time for n nodes, and O(h) space
for the recursion, where h is the height of the tree.

---

Solution: [`tree_diameter.mi`](tree_diameter.mi) · Tests: [`tree_diameter_test.mi`](tree_diameter_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
