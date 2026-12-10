# Hamiltonian path in Miri

Write `hamiltonian_path(graph)`, which finds a path that visits every vertex
of a graph exactly once, by backtracking.

- The graph is given as adjacency lists: `graph[v]` holds the vertices an
  edge leads to from vertex `v`, and vertices are numbered from zero. Edges
  are followed only in their direction, so an undirected graph lists each
  edge under both of its ends. Self-loops and repeated edges may appear.
- Return the vertices of the path in the order it visits them, or `None`
  when the graph has no such path.
- Try the start vertices from 0 up, and from each vertex its edges in the
  order they are listed, and return the first path found. When every list is
  in ascending order, that is the least Hamiltonian path in lexicographic
  order: for the path graph 1 - 0 - 2 - 3 it is `[1, 0, 2, 3]`.
- A graph with no vertices has the empty path; a single vertex is a path by
  itself.
- The problem is NP-complete, so the search may take exponential time; keep
  O(V) memory and recursion no deeper than V.
- Leave the caller's graph unchanged.

---

Solution: [`hamiltonian_path.mi`](hamiltonian_path.mi) · Tests: [`hamiltonian_path_test.mi`](hamiltonian_path_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
