# Articulation points in Miri

An articulation point, also called a cut vertex, is a vertex of an
undirected graph whose removal, together with its edges, splits its
connected component into two or more. Find every articulation point of a
graph in one depth-first search, the method due to Hopcroft and Tarjan.

The graph is given as adjacency lists: `graph[v]` is the list of neighbours of
vertex `v`, the vertices are numbered `0` to `graph.length() - 1`, and every
edge is listed at both of its ends. The graph may be disconnected and may hold
self-loops and parallel edges.

Write `articulation_points(graph)`, which returns the articulation points in
ascending order.

- A vertex alone in its component is not an articulation point, and neither
  is either end of a single edge.
- Self-loops and parallel edges never make a vertex an articulation point.
- A graph with no vertices has none.
- The caller's graph is left unchanged.

The search runs in O(V + E).

---

Solution: [`articulation_points.mi`](articulation_points.mi) · Tests: [`articulation_points_test.mi`](articulation_points_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
