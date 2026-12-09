# Bridges in Miri

A bridge, also called a cut edge or an isthmus, is an edge of an undirected
graph whose removal leaves its two ends in different connected components.
Find every bridge of a graph in one depth-first search, the method due to
Tarjan.

The graph is given as adjacency lists: `graph[v]` is the list of neighbours of
vertex `v`, the vertices are numbered `0` to `graph.length() - 1`, and every
edge is listed at both of its ends. The graph may be disconnected and may hold
self-loops and parallel edges.

Define a struct `Edge` with the fields `source` and `target`, and write
`bridges(graph)`, which returns the bridges as a list of `Edge`. Each bridge
is written with its smaller end as `source`, and the list is sorted by
`source`, then by `target`.

- A self-loop is never a bridge.
- Two parallel edges between the same pair of vertices are never bridges:
  removing one leaves the other.
- A graph with no edges, or no vertices, has no bridges.
- The caller's graph is left unchanged.

The search runs in O(V + E).

---

Solution: [`bridges.mi`](bridges.mi) · Tests: [`bridges_test.mi`](bridges_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
