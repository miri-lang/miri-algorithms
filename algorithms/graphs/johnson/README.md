# Johnson's all-pairs shortest paths in Miri

Johnson's algorithm finds the least total weight between every pair of
vertices of a directed graph. Edges may weigh less than zero, which rules out
running Dijkstra's algorithm from every vertex directly. Johnson's trick is to
reweight the graph first with potentials from the Bellman-Ford algorithm, so
that every weight becomes non-negative, then run Dijkstra's algorithm from each
vertex and undo the reweighting. On a sparse graph it is faster than
Floyd-Warshall, and it detects negative cycles.

A graph is given as adjacency lists of weighted edges: `graph[v]` is the list
of edges leaving vertex `v`, and the vertices are numbered `0` to
`graph.length() - 1`. Each edge is a `WeightedEdge` with two fields: `target`,
the vertex it ends at, and `weight`, which may be negative. The graph may hold
cycles, parallel edges and self-loops.

Write `all_pairs_distances(graph)`. It returns a `Result`.

- `Result.Ok(table)`, a table with one row per vertex. `table[origin][destination]`
  is the least total weight of a route from `origin` to `destination`, or
  `None` when there is none. The distance from a vertex to itself is `0`.
- `Result.Err(cycle)` when a cycle of negative total weight exists. The error
  holds the vertices of one such cycle, in the order its edges are followed,
  the last vertex leading back to the first.

It runs in O(V E + V (V + E) log V) time, and the table takes O(V^2) space.

---

Solution: [`johnson.mi`](johnson.mi) · Tests: [`johnson_test.mi`](johnson_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
