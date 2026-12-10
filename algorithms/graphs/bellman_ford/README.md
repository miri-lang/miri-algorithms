# Bellman-Ford shortest paths in Miri

The Bellman-Ford algorithm finds the least total weight from one source vertex
to every other vertex of a directed graph, and it accepts edges that weigh less
than zero. It also detects a cycle of negative total weight that the source can
reach, for which no least weight exists. Also called the Bellman-Ford-Moore
algorithm, it trades speed for generality: a graph with only non-negative
weights is better served by Dijkstra's algorithm.

A graph is given as adjacency lists of weighted edges: `graph[v]` is the list
of edges leaving vertex `v`, and the vertices are numbered `0` to
`graph.length() - 1`. Each edge is a `WeightedEdge` with two fields: `target`,
the vertex it ends at, and `weight`, which may be negative. The graph may hold
cycles, parallel edges and self-loops.

Write `shortest_distances(graph, source)`. It returns a `Result`.

- `Result.Ok(distances)`, with one entry per vertex: the least total weight of
  a path from `source` to it, or `None` when no path reaches it. The source is
  at distance `0`, unless a negative cycle through it makes that impossible,
  which is the error below.
- `Result.Err(cycle)` when a cycle of negative total weight can be reached from
  `source`. The error holds the vertices of one such cycle, in the order its
  edges are followed, the last vertex leading back to the first. A cycle that
  no path from `source` reaches does not count, and a cycle of total weight
  zero does not count either.

It runs in O(V E).

---

Solution: [`bellman_ford.mi`](bellman_ford.mi) · Tests: [`bellman_ford_test.mi`](bellman_ford_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
