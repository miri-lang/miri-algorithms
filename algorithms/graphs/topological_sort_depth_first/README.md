# Topological sort by depth-first search in Miri

Put the vertices of a directed graph in a line so that every edge points
forwards, such as an order in which to run tasks so that each comes after the
tasks it depends on. Such an order is a topological order, and it exists
exactly when the graph has no cycle. This version, also called Tarjan's
topological sort, finds it with a depth-first search: a vertex is finished
only after everything it leads to, so the reverse of the order in which the
vertices finish is a topological order.

The graph is given as adjacency lists: `graph[v]` is the list of vertices
that the edges leaving `v` point to, and the vertices are numbered `0` to
`graph.length() - 1`. The graph may be empty, and may hold parallel edges and
self-loops.

Write `topological_order(graph)`, returning a `Result`:

- `Result.Ok(order)` holds every vertex once, with the source of every edge
  before its target. Many orders may qualify; return the reverse of the order
  in which a depth-first search finishes the vertices. The search starts from
  vertex `0`, then from each later vertex not reached yet, and follows the
  edges out of a vertex in the order they are listed. A vertex is finished
  when every edge out of it has been followed.
- `Result.Err(cycle)` is returned when the graph has a cycle, and holds the
  first cycle the search closes: distinct vertices with an edge from each one
  to the next and from the last back to the first, starting at the vertex the
  closing edge points to. A self-loop on `v` is the cycle `[v]`.

The search must not recurse once per vertex, so that a chain of many
thousands of vertices is handled. It runs in O(V + E).

---

Solution: [`topological_sort_depth_first.mi`](topological_sort_depth_first.mi) · Tests: [`topological_sort_depth_first_test.mi`](topological_sort_depth_first_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
