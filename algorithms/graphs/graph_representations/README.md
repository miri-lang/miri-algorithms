# Graph representations in Miri

A directed graph on vertices numbered `0` to `V - 1` can be written in three
common ways. Write the conversions between each pair of them.

- An **edge list**: a list of `Edge` values. Define `Edge` as a struct with
  fields `source` and `target`, an edge leading from `source` to `target`.
- **Adjacency lists**: a list `[[int]]` with one entry per vertex; entry `v`
  lists the vertex each edge leaving `v` leads to.
- An **adjacency matrix**: a `V` by `V` list of rows `[[bool]]`; entry
  `[u][v]` is `true` exactly when some edge leads from `u` to `v`.

The six functions are:

- `adjacency_list_from_edges(vertex_count, edges)`: entry `v` lists the
  targets of the edges leaving `v`, in the order the edges are given.
- `edges_from_adjacency_list(graph)`: the edges ordered by source vertex, and
  for one source in the order its list holds them.
- `adjacency_matrix_from_list(graph)`.
- `adjacency_list_from_matrix(matrix)`: each list in ascending order.
- `adjacency_matrix_from_edges(vertex_count, edges)`.
- `edges_from_adjacency_matrix(matrix)`: ordered by source, then by target.

A vertex with no edges keeps its place: an empty list, a row of `false`. A
self-loop is an ordinary edge from a vertex to itself. Parallel edges are kept
by edge lists and adjacency lists, and become one edge in a matrix, which can
only say whether an edge exists. An undirected graph is given as a directed
one with each edge in both directions, so its matrix is symmetric. Every
endpoint must be a vertex of the graph; the caller's graph is left unchanged.

Conversions between edge lists and adjacency lists take O(V + E) time; those
to or from a matrix take O(V² + E).

---

Solution: [`graph_representations.mi`](graph_representations.mi) · Tests: [`graph_representations_test.mi`](graph_representations_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
