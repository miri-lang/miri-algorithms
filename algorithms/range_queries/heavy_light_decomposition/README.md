# Heavy-light decomposition in Miri

Heavy-light decomposition (also called HLD) splits a rooted tree into paths, so
that a path between any two vertices crosses only a few of them. Each vertex
has a position in a flat array, and every path is a run of consecutive positions.
A segment tree over the array then sums a path in a few range queries. It is the
standard way to answer sums and updates along tree paths.

Write a class `HeavyLightDecomposition` that holds an integer on each vertex of
a rooted tree and answers sums along paths.

- `HeavyLightDecomposition(adjacency, root, values)` roots the tree at `root`,
  with `values[v]` on vertex `v`. The tree is given as adjacency lists:
  `adjacency[v]` holds the neighbours of vertex `v`, for the vertices `0` to
  `count - 1` where `count` is the length of `adjacency`. Each edge is listed at
  both of its ends. The program stops when `root` is not a vertex, when the lists
  do not describe one tree on all the vertices, or when `values` does not hold one
  value per vertex. The lists and `values` are not changed.
- `set_value(vertex, value)` replaces the value on `vertex`. Values may be
  negative.
- `path_sum(first, second)` returns the sum of the values on the path between the
  two vertices, both ends included. When `first` and `second` are the same vertex
  it returns that vertex's value.

A vertex that is not in `0` to `count - 1` stops the program.

Building costs O(n) time and space. A path sum costs O(log² n), since it crosses
at most log n heavy paths and sums each stretch in O(log n). A point update costs
O(log n). The decomposition walks the tree with its own stack rather than by
recursion, so a path of 2000 vertices (or more) does not exhaust the call stack.

---

Solution: [`heavy_light_decomposition.mi`](heavy_light_decomposition.mi) · Tests: [`heavy_light_decomposition_test.mi`](heavy_light_decomposition_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
