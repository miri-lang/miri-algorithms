# Breadth-first search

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
