# Cartesian tree in Miri

Also called a min-Cartesian tree. Write `CartesianTree<T>`, a binary tree built
over a list so that reading its nodes in order gives back the list, and every
parent is no larger than its children. The root therefore holds the smallest
element. The tree is also a way to answer range minimum queries: the smallest
element between two positions is found from the tree's shape.

- `CartesianTree<T>(items)` builds the tree in O(n). The nodes are named by
  their positions in `items`, from zero. `items` is not changed.
- `length()` returns the number of nodes.
- `root()` returns the index of the root, or `None` for an empty list. When
  several elements are equally smallest at the top, the earliest is the root.
- `parent(index)` returns the index of the parent of the node at `index`, or
  `None` for the root.
- `children(index)` returns the indices of the children of that node as a
  list: the left child first, then the right child. A node with no children
  gives an empty list.
- `range_minimum(low, high)` returns the index of the smallest element among
  the positions `low` to `high`, both included, or `None` when `low` is above
  `high` or either end lies outside the list. When equal elements are smallest,
  the earliest is returned.

`parent` and `children` stop the program when the index is not below the
length. The cost of `range_minimum` is proportional to the height of the tree,
which is O(n) in the worst case.

The elements may be of any ordered type, such as `int` or `String`.

---

Solution: [`cartesian_tree.mi`](cartesian_tree.mi) · Tests: [`cartesian_tree_test.mi`](cartesian_tree_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
