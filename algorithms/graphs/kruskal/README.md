# Kruskal's minimum spanning tree in Miri

Kruskal's algorithm finds a minimum spanning tree of an undirected weighted
graph: a set of edges that joins every vertex without a cycle and has the least
total weight of any such set. It sorts the edges by weight and takes them
lightest first, skipping any edge whose ends are already joined. A graph in
several pieces has no spanning tree, so the task asks for a spanning forest:
one tree for each connected component.

The graph is given as a list of undirected edges, each listed once. The
vertices are numbered `0` to `vertex_count - 1`. An `Edge` has three fields:
`first` and `second`, the two ends, and `weight`. Parallel edges are allowed,
and so are self-loops, which are never kept. Weights may be zero or negative.

Write `minimum_spanning_forest(vertex_count, edges)`. It returns a
`SpanningForest` with two fields:

- `edges`, the edges of a minimum spanning forest, taken from `edges` in
  ascending order of weight. Among edges of equal weight any choice that keeps
  the total least is correct.
- `total_weight`, the sum of the weights of those edges.

A connected graph of `n` vertices gives `n - 1` edges, and a graph with `c`
components gives `n - c`. A graph with no vertices, or with no edges, gives an
empty forest of weight `0` (every vertex is a tree of its own). The argument
`edges` is not changed. Every endpoint must be below `vertex_count`.

The sets of connected vertices are kept in a disjoint-set forest with path
compression and union by size, so that each check whether two vertices are
already joined costs almost constant time. The algorithm runs in O(E log E)
time for E edges, the sorting being the dominant cost.

---

Solution: [`kruskal.mi`](kruskal.mi) · Tests: [`kruskal_test.mi`](kruskal_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
