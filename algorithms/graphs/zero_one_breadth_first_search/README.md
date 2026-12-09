# 0-1 BFS in Miri

0-1 breadth-first search (0-1 BFS) finds shortest distances in a graph whose
edges each weigh either 0 or 1, in linear time and without a priority queue.
It fits problems such as the fewest walls to break on the way through a maze,
or the fewest edges to reverse to reach a vertex.

A directed graph is given as adjacency lists of weighted edges: `graph[v]`
is the list of edges leaving vertex `v`, and the vertices are numbered `0` to
`graph.length() - 1`. Each edge is a `WeightedEdge` with two fields: `target`,
the vertex it ends at, and `weight`, which is `0` or `1`. The graph may hold
cycles, including cycles of zero weight, and parallel edges.

Write `zero_one_distances(graph, source)`. It returns one entry per vertex:
the least total weight of a path from `source` to it, or `None` when no path
reaches it. The source is at distance `0`.

It runs in O(V + E).

---

Solution: [`zero_one_breadth_first_search.mi`](zero_one_breadth_first_search.mi) · Tests: [`zero_one_breadth_first_search_test.mi`](zero_one_breadth_first_search_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
