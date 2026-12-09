# Depth-first search in Miri

A graph is given as adjacency lists: `graph[v]` is the list of neighbours of
vertex `v`, and the vertices are numbered `0` to `graph.length() - 1`. Edges
may be directed, and the graph may hold cycles, self-loops and parallel edges.

Write two functions that return the vertices reachable from `start` in the
order a depth-first search visits them: `start` first; then, for each
neighbour of the current vertex in the order they are listed, a vertex not
yet visited is visited and everything reachable from it is explored before
the next neighbour is tried. Each vertex appears once.

- `depth_first_order(graph, start)` is recursive.
- `depth_first_order_with_stack(graph, start)` uses an explicit stack instead
  of recursion, and returns exactly the same order. It must handle a path of
  thousands of vertices.

Both run in O(V + E).

---

Solution: [`depth_first_search.mi`](depth_first_search.mi) · Tests: [`depth_first_search_test.mi`](depth_first_search_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
