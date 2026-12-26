# Mutable directed graph in Miri

A directed graph is a set of vertices joined by one-way edges. Programs often
need to change a graph as they go: add and remove vertices and edges, and then
ask which vertices can be reached from a given one. Write `Graph<T>`, a
directed graph whose vertices carry labels of any type, with these operations:

- `Graph()` creates a graph with no vertices and no edges.
- `add_vertex(label)` adds a vertex carrying `label` and returns its handle.
  The new vertex has no edges. Two vertices may carry equal labels; they are
  still two vertices.
- `remove_vertex(handle)` removes the vertex together with every edge into or
  out of it, and returns its label. It returns `None` when `handle` is stale.
- `label(handle)` returns the label of the vertex, or `None` when `handle` is
  stale.
- `add_edge(origin, destination)` adds an edge from one vertex to another and
  answers `true`. It answers `false` and changes nothing when either handle is
  stale or the edge is already there. A vertex may have an edge to itself.
- `remove_edge(origin, destination)` removes an edge and answers `true`, or
  answers `false` when there is no such edge.
- `has_edge(origin, destination)` answers whether the edge is there.
- `successors(handle)` returns the handles of the vertices the vertex has an
  edge to, or `None` when `handle` is stale.
- `reachable(handle)` returns the labels of every vertex that can be reached
  from the vertex by following edges, the vertex itself included, or `None`
  when `handle` is stale. Each label appears once.
- `vertex_count()` reports how many vertices the graph holds.

A handle names its vertex for as long as the vertex stays in the graph. Once
the vertex is removed its handle is stale, and every operation that takes it
answers `None` or `false` and changes nothing, even after a later
`add_vertex` has taken the room the removed vertex left.

`add_vertex`, `label`, `successors` and `vertex_count` take constant time.
The others take time proportional to the number of edges they touch;
`reachable` takes time proportional to the vertices and edges it visits.

---

Solution: [`graph_with_node_handles.mi`](graph_with_node_handles.mi) · Tests: [`graph_with_node_handles_test.mi`](graph_with_node_handles_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
