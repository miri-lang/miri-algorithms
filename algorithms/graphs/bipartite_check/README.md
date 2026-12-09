# Bipartite check in Miri

Decide whether the vertices of an undirected graph can be split into two
sides so that every edge runs from one side to the other, and if they can,
return the two sides. This is also called two-colouring a graph: a graph is
bipartite exactly when it has no cycle of odd length.

The graph is given as adjacency lists: `graph[v]` is the list of neighbours
of vertex `v`, the vertices are numbered `0` to `graph.length() - 1`, and
every edge is listed at both of its ends. The graph may be empty, may fall
apart into several pieces, and may hold parallel edges and self-loops.

Define a struct `Bipartition` with two fields, `left` and `right`, each a
list of vertices in increasing order, and write `bipartition(graph)`:

- It returns `Some(Bipartition(left, right))` when the graph is bipartite.
  Every vertex is on exactly one side, and no edge joins two vertices of the
  same side.
- The split of a connected piece is fixed once one of its vertices is placed.
  Put the lowest-numbered vertex of each piece on the left; a vertex with no
  edges is a piece of its own and goes on the left too. The empty graph has
  two empty sides.
- It returns `None` when no split exists. A vertex with a self-loop is joined
  to itself, so a graph with one is not bipartite.

It runs in O(V + E).

---

Solution: [`bipartite_check.mi`](bipartite_check.mi) · Tests: [`bipartite_check_test.mi`](bipartite_check_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
