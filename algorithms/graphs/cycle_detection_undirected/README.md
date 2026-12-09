# Cycle detection in an undirected graph in Miri

Decide whether an undirected graph has a cycle, and if it has, name one. A
graph without a cycle is a forest, so the same question is whether the graph
is a forest.

The graph is given as adjacency lists: `graph[v]` is the list of neighbours
of vertex `v`, the vertices are numbered `0` to `graph.length() - 1`, and
every edge is listed at both of its ends. The graph may be empty, may fall
apart into several pieces, and may hold self-loops and parallel edges.

Write `find_cycle(graph)`. It returns `None` when the graph has no cycle, and
otherwise `Some(cycle)`: a list of distinct vertices in which each one is
joined by an edge to the next, and the last to the first. Walking an edge and
straight back along the same edge is not a cycle. A self-loop on `v` is the
cycle `[v]`, and two edges joining `u` and `v` form the cycle `[u, v]`.

When there are several cycles, return the first one a depth-first search
closes: the search starts from vertex `0`, then from each later vertex not
reached yet, and looks at the neighbours of a vertex in the order they are
listed. The cycle starts at the vertex the closing edge leads back to and
follows the search's path from there. For the path `0 - 1 - 2 - 3 - 4` with
the extra edge `4 - 2`, the answer is `[2, 3, 4]`.

The search must not recurse once per vertex, so that a path of many thousands
of vertices is handled. It runs in O(V + E).

---

Solution: [`cycle_detection_undirected.mi`](cycle_detection_undirected.mi) · Tests: [`cycle_detection_undirected_test.mi`](cycle_detection_undirected_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
