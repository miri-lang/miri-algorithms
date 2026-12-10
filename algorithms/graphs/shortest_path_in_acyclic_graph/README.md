# Shortest paths in a directed acyclic graph in Miri

Shortest paths in a directed acyclic graph (a DAG) finds the least total
weight of a path from one source vertex to every other vertex, when the graph
has no cycles. Because there are no cycles, the answer is found in one pass
over the vertices in topological order, and the edge weights may be negative,
which Dijkstra's algorithm cannot handle. It suits task schedules, project
plans and any chain of dependent steps where each step has a cost or a gain.

A directed graph is given as adjacency lists of weighted edges: `graph[v]` is
the list of edges leaving vertex `v`, and the vertices are numbered `0` to
`graph.length() - 1`. Each edge is a `WeightedEdge` with two fields: `target`,
the vertex it ends at, and `weight`, an integer that may be negative or zero.
Parallel edges are allowed.

Define the `WeightedEdge` struct and write
`dag_distances(graph, source)`, where `source` is a vertex. If the graph has
no cycle, the result is `Result.Ok` holding one entry per vertex: the least
total weight of a path from `source` to it, or `None` when no path reaches
it. The source is at distance `0`. If the graph has a cycle, the result is
`Result.Err` holding, in increasing order, the vertices that could not be
placed in a topological order: those on a cycle and those reached from one. A
self-loop is a cycle.

The algorithm runs in O(V + E) time.

---

Solution: [`shortest_path_in_acyclic_graph.mi`](shortest_path_in_acyclic_graph.mi) · Tests: [`shortest_path_in_acyclic_graph_test.mi`](shortest_path_in_acyclic_graph_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
