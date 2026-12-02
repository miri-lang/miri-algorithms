# Breadth-first search in Miri

A graph is given as adjacency lists: `graph[v]` is the list of neighbours of
vertex `v`, and the vertices are numbered `0` to `graph.length() - 1`. Edges
may be directed, and the graph may hold cycles, self-loops and parallel edges.

Write two functions:

- `breadth_first_order(graph, start)` returns the vertices reachable from
  `start` in the order a breadth-first search visits them: `start` first, then
  its neighbours in the order they are listed, then theirs. Each vertex appears
  once.
- `shortest_distances(graph, start)` returns one entry per vertex: the number
  of edges on a shortest path from `start` to it, or `None` for a vertex no
  path reaches.

Both run in O(V + E).

---

Solution: [`breadth_first_search.mi`](breadth_first_search.mi) · Tests: [`breadth_first_search_test.mi`](breadth_first_search_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
