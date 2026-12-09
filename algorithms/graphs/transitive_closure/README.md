# Transitive closure (Warshall's algorithm) in Miri

Given a directed graph, find for every pair of vertices whether one can reach
the other. The answer is the transitive closure of the graph, also called its
reachability matrix, and Warshall's algorithm (the boolean form of
Floyd–Warshall) computes it in place of the adjacency matrix.

The graph is given as an adjacency matrix: `edges[i][j]` is `true` when there
is an edge from vertex `i` to vertex `j`, and the vertices are numbered `0` to
`edges.length() - 1`. The matrix is square, may be empty, and may hold
self-loops on its diagonal.

Write `transitive_closure(edges)`, returning a matrix of the same size in
which `[i][j]` is `true` exactly when a path of one or more edges leads from
`i` to `j`. A vertex reaches itself only when it lies on a cycle or has a
self-loop; a path of no edges does not count. The caller's matrix is left
unchanged.

It runs in O(V^3).

---

Solution: [`transitive_closure.mi`](transitive_closure.mi) · Tests: [`transitive_closure_test.mi`](transitive_closure_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
