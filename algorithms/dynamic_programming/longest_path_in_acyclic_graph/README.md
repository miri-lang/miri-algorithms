# Longest path in an acyclic graph in Miri

Also called the longest path in a directed acyclic graph, or the critical path
when the weights are durations. Write `longest_path_in_acyclic_graph(edges)`,
where `edges[v]` lists the edges that leave vertex `v`, and an `Edge` has the
vertex it leads `to` and a `weight`. A path is a sequence of vertices joined by
edges, and its length is the sum of the weights of its edges. Return
`Result.Ok(Path)` with the longest path and its `length`, the vertices it
visits in order.

- A path may start at any vertex and may be a single vertex, of length zero.
  Weights may be negative, so when every edge is negative the answer is a
  single vertex.
- When several paths share the longest length, any one of them may be
  returned.
- An empty graph has the empty path, of length zero.
- When the edges form a cycle, there is no longest path: return
  `Result.Err` holding, in increasing order, the vertices that cannot be put in
  a topological order, which are those on a cycle and those reached from one.
- An edge that leads to a vertex that does not exist stops the program.
- The time is O(V + E) for V vertices and E edges.

---

Solution: [`longest_path_in_acyclic_graph.mi`](longest_path_in_acyclic_graph.mi) · Tests: [`longest_path_in_acyclic_graph_test.mi`](longest_path_in_acyclic_graph_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
