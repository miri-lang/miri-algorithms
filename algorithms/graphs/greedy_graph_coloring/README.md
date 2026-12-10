# Greedy graph coloring in Miri

Greedy coloring gives each vertex of an undirected graph a color, counting from
zero, so that no two adjacent vertices share one. The vertices are visited in
some order, and each takes the smallest color that none of its neighbours
already holds. The result is always a proper coloring, but the number of
colors depends on the order. Welsh and Powell proposed visiting the vertices in
order of decreasing degree, which often keeps the count low. Greedy coloring
never needs more colors than one more than the largest degree.

The graph is given as adjacency lists: `graph[v]` lists the neighbours of
vertex `v`, and the vertices are numbered `0` to `graph.length() - 1`. Each
edge is listed at both of its ends. Parallel entries are harmless. A self-loop
can never be properly colored, so it is ignored.

Write two functions:

- `greedy_coloring(graph, order)` colors the vertices in the order given. The
  `order` must list each vertex exactly once; otherwise the result is an error
  rather than a coloring. On success it returns the color of every vertex, with
  the color of vertex `v` at index `v`.
- `welsh_powell_coloring(graph)` colors the vertices in Welsh–Powell order: by
  decreasing degree, with vertices of equal degree in increasing order of
  number. It returns the colors in the same form.

Colors start at `0`. An empty graph has no vertices and therefore gives an
empty list of colors. The `graph` argument is not changed. `welsh_powell_order(graph)` returns the
vertices in the Welsh–Powell order.

Greedy coloring in a fixed order takes O(V + E) time. The Welsh–Powell order
adds an O(V log V) sort.

---

Solution: [`greedy_graph_coloring.mi`](greedy_graph_coloring.mi) · Tests: [`greedy_graph_coloring_test.mi`](greedy_graph_coloring_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
