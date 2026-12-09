# Tree check in Miri

Decide whether an undirected graph is a tree: whether it is connected and has
no cycle. A graph with `n` vertices is a tree exactly when it is connected and
has `n - 1` edges, which is the characterisation the check can use.

The graph is given as adjacency lists: `graph[v]` is the list of neighbours
of vertex `v`, the vertices are numbered `0` to `graph.length() - 1`, and
every edge is listed at both of its ends. The graph may hold parallel edges
and self-loops; a self-loop is listed twice at its one vertex.

Write `is_tree(graph)`, returning a `bool`:

- `true` when the graph has at least one vertex, every vertex can be reached
  from every other, and there is no cycle. A single vertex with no edges is a
  tree.
- `false` otherwise. A graph with no vertices is not a tree, and neither is
  one with a self-loop or two edges between the same pair of vertices, since
  each of those is a cycle.

It runs in O(V + E).

---

Solution: [`is_tree.mi`](is_tree.mi) · Tests: [`is_tree_test.mi`](is_tree_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
