# Shortest path reconstruction in Miri

A breadth-first search finds how far every vertex is from a source; with one
more record per vertex it also finds the path. This task recovers a shortest
path through parent links, the shortest-path tree a breadth-first search
leaves behind.

A graph is given as adjacency lists: `graph[v]` is the list of neighbours of
vertex `v`, and the vertices are numbered `0` to `graph.length() - 1`. Edges
may be directed, and the graph may hold cycles, self-loops and parallel edges.

Write two functions:

- `breadth_first_parents(graph, source)` runs a breadth-first search from
  `source`, following each vertex's edges in the order they are listed, and
  returns one entry per vertex: the vertex it was first reached from, or
  `None` for the source itself and for every vertex the search does not
  reach. It runs in O(V + E).
- `path_to(parents, source, target)` takes what `breadth_first_parents`
  returned for `source` and returns a shortest path from `source` to
  `target`, as the list of its vertices from `source` to `target`, or `None`
  when `target` was not reached. The path from `source` to itself is
  `[source]`. It runs in time proportional to the length of the path.

---

Solution: [`path_reconstruction.mi`](path_reconstruction.mi) · Tests: [`path_reconstruction_test.mi`](path_reconstruction_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
