# Floyd-Warshall all-pairs shortest paths in Miri

The Floyd-Warshall algorithm finds the least total weight between every pair
of vertices of a directed graph at once, and edges may weigh less than zero.
It also supplies a table from which one shortest route between any two
vertices can be rebuilt, and it detects negative cycles. Also called the
Floyd-Warshall-Roy algorithm, it is the simplest all-pairs method: a few nested
loops over the vertices, with no priority queue.

A graph is given as adjacency lists of weighted edges: `graph[v]` is the list
of edges leaving vertex `v`, and the vertices are numbered `0` to
`graph.length() - 1`. Each edge is a `WeightedEdge` with two fields: `target`,
the vertex it ends at, and `weight`, which may be negative. The graph may hold
cycles, parallel edges and self-loops.

Write `floyd_warshall(graph)`. It returns a `Result`.

- `Result.Ok(paths)`, where `paths` is a `ShortestPaths` with two tables over
  every pair of vertices. `paths.distances[origin][destination]` is the least
  total weight of a route from `origin` to `destination`, or `None` when there
  is none; a vertex is at distance `0` from itself. `paths.next_hop[origin][destination]`
  is the vertex that follows `origin` on such a route, or `None` when there is
  none.
- `Result.Err(vertices)` when a negative cycle exists. The error holds, in
  increasing order, some vertices that have a negative distance to themselves.
  Each lies on a closed walk of negative weight, and at least one lies on a
  negative cycle.

Also write `shortest_path(paths, source, target)`. It returns the vertices of
one least-weight route, `source` first and `target` last, or `None` when
`target` cannot be reached. The route from a vertex to itself is that vertex
alone.

It runs in O(V^3) time and O(V^2) space.

---

Solution: [`floyd_warshall.mi`](floyd_warshall.mi) · Tests: [`floyd_warshall_test.mi`](floyd_warshall_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
