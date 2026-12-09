# Connected components in Miri

A connected component of an undirected graph is a largest set of vertices
any two of which are joined by a path. Every vertex belongs to exactly one.

An undirected graph is given as adjacency lists: `graph[v]` is the list of
neighbours of vertex `v`, every edge is listed at both of its ends, and the
vertices are numbered `0` to `graph.length() - 1`. The graph may hold
cycles, self-loops and parallel edges.

Write two functions:

- `connected_components(graph)` returns the components, each as the list of
  its vertices in ascending order, the components ordered by their smallest
  vertex. An isolated vertex is a component of its own; an empty graph has no
  components.
- `component_labels(graph)` returns one entry per vertex: the position of
  its component in the list `connected_components` returns. Two vertices
  have the same label exactly when a path joins them.

Both run in O(V + E), apart from putting each component's vertices in order.

---

Solution: [`connected_components.mi`](connected_components.mi) · Tests: [`connected_components_test.mi`](connected_components_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
