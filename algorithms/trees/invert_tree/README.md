# Binary tree inversion in Miri

Also called mirroring a binary tree. A binary tree is either empty or a node
holding a key, a left subtree and a right subtree. Inverting a tree gives its
mirror image: at every node the left and right subtrees trade places, so
reading the result from left to right gives the keys of the original read
from right to left.

- `invert(tree)` returns the mirror image of `tree`. The tree passed in is left
  as it was. An empty tree inverts to an empty tree, and inverting twice gives
  back the original tree.
- The keys play no part: no comparison is made, so the tree need not be a
  search tree. Keys can be of any type.

The inversion takes O(n) time for a tree of n nodes, and O(h) space for the
recursion, where h is the height of the tree.

---

Solution: [`invert_tree.mi`](invert_tree.mi) · Tests: [`invert_tree_test.mi`](invert_tree_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
