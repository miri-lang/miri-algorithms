# Topological sort (Kahn's algorithm) in Miri

Put the vertices of a directed graph in a line so that every edge points
forwards: the order in which to take courses so that each comes after its
prerequisites, or to build modules so that each comes after what it depends
on. Such an order is a topological order, and it exists exactly when the
graph has no cycle. Kahn's algorithm finds it by repeatedly taking a vertex
that no remaining edge points to.

The graph is given as adjacency lists: `graph[v]` is the list of vertices
that the edges leaving `v` point to, and the vertices are numbered `0` to
`graph.length() - 1`. The graph may be empty, and may hold parallel edges and
self-loops.

Write `topological_order(graph)`, returning a `Result`:

- `Result.Ok(order)` holds every vertex once, with the source of every edge
  before its target. Many orders may qualify; return the one in which the
  vertices free to go wait in a first-in, first-out queue. The vertices that
  no edge points to start in the queue in increasing order. Taking a vertex
  out removes its edges, in the order they are listed, and each vertex left
  with no edge pointing to it joins the back of the queue.
- `Result.Err(unplaced)` is returned when the graph has a cycle. It lists, in
  increasing order, the vertices that could not be placed: those on a cycle
  and those that a cycle leads to. A self-loop is a cycle.

It runs in O(V + E).

---

Solution: [`topological_sort_kahn.mi`](topological_sort_kahn.mi) · Tests: [`topological_sort_kahn_test.mi`](topological_sort_kahn_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
