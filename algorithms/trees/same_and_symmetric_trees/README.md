# Same tree and symmetric tree in Miri

Two questions about binary trees, each answered without building anything new.

A binary tree is either empty or a node holding a key, a left subtree and a
right subtree.

- `same_tree(first, second)` returns whether the two trees are structurally
  equal: the same shape, with equal keys at every position. Two empty trees
  are the same; an empty tree and a non-empty one are not.
- `symmetric(tree)` returns whether the tree is its own mirror image: its left
  subtree is the mirror image of its right subtree, so that each key on the
  left has an equal key at the mirrored position on the right. An empty tree
  and a single node are symmetric.

Neither question changes the trees it is asked about. A check stops at the
first place where the two trees differ, so `same_tree` takes O(min(n, m)) time
for trees of n and m nodes, and `symmetric` takes O(n) for a tree of n nodes.
Both use O(h) space for the recursion, where h is the height of the tree.

---

Solution: [`same_and_symmetric_trees.mi`](same_and_symmetric_trees.mi) · Tests: [`same_and_symmetric_trees_test.mi`](same_and_symmetric_trees_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
