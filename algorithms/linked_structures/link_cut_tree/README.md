# Link-cut tree in Miri

Also called a dynamic tree. Write `LinkCutForest`, a forest of rooted trees on
the vertices 0 to n - 1 that supports cutting and linking edges as well as
path queries. Every vertex carries an integer value, which starts at 0. At the
start every vertex is the root of a tree of its own.

- `LinkCutForest(count)` creates `count` vertices, each a single-vertex tree, in
  O(n).
- `link(child, parent)` makes `child` a child of `parent` and returns `true`.
  It returns `false` and changes nothing when `child` is not the root of its
  tree, or when `parent` is in the same tree as `child`, since that would close
  a cycle.
- `cut(vertex)` removes the edge from `vertex` to its parent and returns `true`.
  It returns `false` and changes nothing when `vertex` is already a root.
- `find_root(vertex)` returns the root of the tree that holds `vertex`.
- `connected(first, second)` returns whether the two vertices are in the same
  tree.
- `path_sum(vertex)` returns the sum of the values on the path from `vertex` up
  to the root of its tree, both ends included.
- `set_value(vertex, value)` replaces the value of `vertex`.

Each operation costs O(log n) amortised. Any vertex outside 0 to `count` - 1
stops the program.

---

Solution: [`link_cut_tree.mi`](link_cut_tree.mi) · Tests: [`link_cut_tree_test.mi`](link_cut_tree_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
