# Borůvka's minimum spanning tree in Miri

Borůvka's algorithm, also called Sollin's algorithm, finds a minimum spanning
tree of an undirected weighted graph: a set of edges that joins every vertex
without a cycle and has the least total weight of any such set. It works in
rounds. In each round every component picks its lightest edge leading out of
it, and all the picked edges are added at once. Every round at least halves
the number of components. A graph in several pieces has no spanning tree, so
the task asks for a spanning forest: one tree for each connected component.

The graph is given as a list of undirected edges, each listed once. The
vertices are numbered `0` to `vertex_count - 1`. An `Edge` has three fields:
`first` and `second`, the two ends, and `weight`. Parallel edges are allowed,
and so are self-loops, which are never kept. Weights may be zero or negative.

Write `minimum_spanning_forest(vertex_count, edges)`. It returns a
`SpanningForest` with two fields:

- `edges`, the edges of a minimum spanning forest, in the order the rounds
  chose them. The edges are taken from `edges`.
- `total_weight`, the sum of the weights of those edges.

Two components may choose the same edge, which is then kept once. When
several edges have the same weight, the earliest one in `edges` is preferred,
which keeps the choices free of cycles. Any forest of least total weight is
correct.

A connected graph of `n` vertices gives `n - 1` edges, and a graph with `c`
components gives `n - c`. A graph with no vertices, or with no edges, gives an
empty forest of weight `0`. The argument `edges` is not changed. Every
endpoint must be below `vertex_count`.

The algorithm runs in O(E log V) time: there are O(log V) rounds, and each one
scans the edges once.

---

Solution: [`boruvka.mi`](boruvka.mi) · Tests: [`boruvka_test.mi`](boruvka_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
