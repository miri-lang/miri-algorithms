# Cycle detection in a directed graph in Miri

Decide whether a directed graph has a cycle, and if it has, name one. The
classic method is depth-first search with three colours (white, grey and
black), also called finding a back edge.

The graph is given as adjacency lists: `graph[v]` is the list of vertices
that the edges leaving `v` point to, and the vertices are numbered `0` to
`graph.length() - 1`. The graph may be empty, and may hold self-loops and
parallel edges.

Write `find_cycle(graph)`. It returns `None` when the graph has no cycle, and
otherwise `Some(cycle)`: a list of distinct vertices with an edge from each
one to the next and from the last back to the first. A self-loop on `v` is the
cycle `[v]`, and two edges `u -> v` and `v -> u` form the cycle `[u, v]`.

When there are several cycles, return the first one a depth-first search
closes: the search starts from vertex `0`, then from each later vertex not
reached yet, and follows the edges out of a vertex in the order they are
listed. The cycle starts at the vertex the closing edge points to and follows
the search's path from there. In `0 -> 1 -> 2 -> 3 -> 1`, the answer is
`[1, 2, 3]`.

The search must not recurse once per vertex, so that a path of many thousands
of vertices is handled. It runs in O(V + E).

---

Solution: [`cycle_detection_directed.mi`](cycle_detection_directed.mi) · Tests: [`cycle_detection_directed_test.mi`](cycle_detection_directed_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
