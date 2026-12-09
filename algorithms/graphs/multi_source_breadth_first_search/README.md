# Multi-source breadth-first search in Miri

Multi-source breadth-first search finds, for every vertex of a graph, how
far it is from the nearest of several starting points, in a single search.
It answers questions such as how far each cell is from the nearest exit, or
how many steps a fire started in several places takes to reach each house.

A graph is given as adjacency lists: `graph[v]` is the list of neighbours of
vertex `v`, and the vertices are numbered `0` to `graph.length() - 1`. Edges
may be directed, and the graph may hold cycles.

Write `nearest_source_distances(graph, sources)`. It returns one entry per
vertex: the number of edges on a shortest path to it from whichever vertex
in `sources` is nearest, or `None` when no source reaches it.

- Every source is at distance `0`. A source may be listed more than once,
  and the order of the sources does not change the answer.
- With no sources, no vertex is reached.
- It runs in O(V + E), however many sources there are: one breadth-first
  search per source is not the answer.

---

Solution: [`multi_source_breadth_first_search.mi`](multi_source_breadth_first_search.mi) · Tests: [`multi_source_breadth_first_search_test.mi`](multi_source_breadth_first_search_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
