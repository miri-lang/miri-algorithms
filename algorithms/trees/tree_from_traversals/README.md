# Binary tree from pre-order and in-order traversals in Miri

Given the keys of a binary tree in pre-order and in in-order, rebuild the
tree. Its keys are distinct. This is also called reconstructing a tree from
its traversals. Pre-order lists the root first, then the whole left subtree,
then the whole right subtree. In-order lists the left subtree, then the root,
then the right subtree. Together the two sequences fix the tree when no key
repeats.

Write `tree_from_traversals(pre_order, in_order)`, which takes two lists of
keys of any type that can be used as a map key, and returns a binary tree
whose pre-order is `pre_order` and whose in-order is `in_order`. A tree is
either empty or a node holding a key, a left subtree and a right subtree.

- Two empty lists give the empty tree.
- A key that occurs twice in `in_order` is refused with an error, since the
  keys are required to be distinct.
- A pair that cannot come from one tree is refused with an error. This covers
  lists of different lengths, a key that appears in one list and not the
  other, and a pre-order that repeats a key.

Both lists are left as they were. The result is returned as a `Result`, with
the tree in `Ok` and a message naming the problem in `Err`. Building takes
time linear in the number of keys.

---

Solution: [`tree_from_traversals.mi`](tree_from_traversals.mi) · Tests: [`tree_from_traversals_test.mi`](tree_from_traversals_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
