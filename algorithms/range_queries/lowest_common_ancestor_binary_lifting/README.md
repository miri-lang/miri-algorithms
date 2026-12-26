# Lowest common ancestor by binary lifting in Miri

The lowest common ancestor of two vertices of a rooted tree is the vertex
farthest from the root that is an ancestor of both. A vertex counts as its own
ancestor. Binary lifting (also called the doubling method) answers these queries
after one preprocessing pass. It stores, for each vertex, its ancestors `1, 2, 4,
8, ...` edges up, and climbs in jumps of powers of two.

Write a class `LowestCommonAncestors`. It is built once from a tree and then
answers queries about it.

- `LowestCommonAncestors(adjacency, root)` roots the tree at `root`. The tree is
  given as adjacency lists: `adjacency[v]` holds the neighbours of vertex `v`,
  for the vertices `0` to `count - 1` where `count` is the length of
  `adjacency`. Each edge is listed at both of its ends. A `root` that is not a
  vertex, or lists that do not describe one tree on all the vertices (a cycle, or
  a vertex cut off from the rest), stop the program. A `count` of zero also stops
  it, since there is then no vertex to root at. The adjacency lists are not
  changed.
- `depth(vertex)` returns the number of edges between the root and `vertex`. The
  root has depth `0`.
- `ancestor(vertex, steps)` returns the ancestor `steps` edges above `vertex`,
  and `vertex` itself for zero steps. It returns `None` when `steps` is more than
  the depth of `vertex`, because the root has no ancestor above it.
- `lowest_common_ancestor(first, second)` returns the common ancestor that is
  farthest from the root.
- `distance(first, second)` returns the number of edges on the path between the
  two vertices.

A vertex that is not in `0` to `count - 1` stops the program, and so does a
negative `steps`.

Building the table costs O(n log n) time and space. Each `ancestor`,
`lowest_common_ancestor` and `distance` query costs O(log n), and `depth` costs
O(1).

---

Solution: [`lowest_common_ancestor_binary_lifting.mi`](lowest_common_ancestor_binary_lifting.mi) · Tests: [`lowest_common_ancestor_binary_lifting_test.mi`](lowest_common_ancestor_binary_lifting_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
