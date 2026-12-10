# Dijkstra's shortest paths in Miri

Dijkstra's algorithm finds the least total weight from one source vertex to
every vertex of a directed graph, and one shortest route to a chosen vertex.
It is the usual choice for road maps, network routing and any graph where every
edge costs zero or more.

A graph is given as adjacency lists of weighted edges: `graph[v]` is the list
of edges leaving vertex `v`, and the vertices are numbered `0` to
`graph.length() - 1`. Each edge is a `WeightedEdge` with two fields: `target`,
the vertex it ends at, and `weight`, the cost of following it. Every weight
must be zero or more. The graph may hold cycles, parallel edges and self-loops.

Write two functions.

- `shortest_distances(graph, source)` returns one entry per vertex: the least
  total weight of a path from `source` to it, or `None` when no path reaches
  it. The source is at distance `0`.
- `shortest_path(graph, source, target)` returns the vertices of one
  least-weight path, `source` first and `target` last, as a list. It returns
  `None` when `target` cannot be reached. When `source` is `target` the path is
  the single vertex. Where several paths are equally short, any one of them may
  be returned.

A weight below zero is outside the task: the program stops when it meets one.

Use a binary min-heap as the priority queue, so the search runs in
O((V + E) log V).

---

Solution: [`dijkstra.mi`](dijkstra.mi) · Tests: [`dijkstra_test.mi`](dijkstra_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
