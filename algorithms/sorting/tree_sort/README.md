# Tree sort in Miri

Tree sort, also called binary tree sort, sorts by building a binary search
tree from the elements and then reading the tree back in order. Write
`tree_sort(items)`, which returns the elements of a list in ascending order
using it, and the helper it is built on, `insert(tree, element)`, which adds
one element to a tree and returns the new tree.

- The tree is a value: `insert` returns a new tree and leaves the old one as it
  was. An empty tree is `Empty`, and a node holds a left subtree, an element
  and a right subtree.
- An element goes left of a node when it is smaller than the node's element,
  and right otherwise, so equal elements are kept, every copy of them.
- It works for any element type that can be compared with `<` and `>`:
  numbers, strings, and types that define their own ordering.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- The sort is stable: elements that compare equal keep their relative order.
- The running time is O(n log n) when the elements arrive in random order, and
  O(n^2) when they arrive already sorted or reversed, because the tree then
  becomes a single path.
- An empty list and a single-element list are returned unchanged.

---

Solution: [`tree_sort.mi`](tree_sort.mi) · Tests: [`tree_sort_test.mi`](tree_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
