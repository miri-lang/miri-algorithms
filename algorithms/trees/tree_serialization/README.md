# Binary tree serialization in Miri

Write a binary tree of ints as text, and read the text back into the same
tree. This is also called encoding a tree, or a tree's string form. A tree
is either empty or a node holding a key, a left subtree and a right subtree.

- `tree_to_text(tree)` returns the text of the tree. The keys are written in
  pre-order, the root first, then the whole left subtree, then the whole
  right subtree. Keys are separated by single spaces, and each empty subtree
  is written as a dot. The empty tree is the text `.`, and a tree of one key
  is `5 . .`. A tree whose root is 1, whose left child is 2 and whose right
  child is 3 is written `1 2 . . 3 . .`.
- `tree_from_text(text)` reads the text back. Text written by `tree_to_text`
  gives back the same tree, so writing the tree again gives the same text.

Reading refuses text that is not one complete tree, with an error that names
the position of the token where the trouble starts, counted from 0. A token
that is neither an int nor a dot is refused, as is a key too large for an
`int`. Text that ends before the tree is complete is refused, and so are
tokens left over after a complete tree. The empty text is refused too.
Keys may be negative, and a leading `+` is accepted.

Writing and reading take time linear in the number of keys.

---

Solution: [`tree_serialization.mi`](tree_serialization.mi) · Tests: [`tree_serialization_test.mi`](tree_serialization_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
