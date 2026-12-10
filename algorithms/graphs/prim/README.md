# Prim's minimum spanning tree in Miri

Prim's algorithm, also called the Jarník or Prim–Jarník algorithm, finds a
minimum spanning tree of an undirected weighted graph: a set of edges that
joins every vertex without a cycle and has the least total weight of any such
set. It grows one tree from a single vertex, always taking the lightest edge
that leads out of the tree. A graph in several pieces has no spanning tree, so
the task asks for a spanning forest: one tree for each connected component.

The graph is given as adjacency lists of weighted edges. `graph[v]` is the
list of edges at vertex `v`, and the vertices are numbered `0` to
`graph.length() - 1`. Each edge is a `WeightedEdge` with two fields: `target`,
the vertex at the other end, and `weight`. An edge between `u` and `v` appears
in both `graph[u]` and `graph[v]` with the same weight. A self-loop appears
once. Parallel edges are allowed. Weights may be zero or negative.

Write `minimum_spanning_forest(graph)`. It returns a `SpanningForest` with two
fields:

- `edges`, a list of `SpanningEdge` values, each with `parent`, `child` and
  `weight`, that together form a minimum spanning forest. Each edge joins two
  vertices of the same component; the order of the edges and the orientation
  of each (which end is `parent`) are not fixed.
- `total_weight`, the sum of the weights of those edges.

The forest has one tree per connected component, so a connected graph of `n`
vertices gives `n - 1` edges and a graph with `c` components gives `n - c`. A
graph with no vertices gives the empty forest with total weight `0`. A vertex
with no edges is a tree of its own. Among edges of equal weight any choice
that keeps the total least is correct.

The algorithm runs in O(E log V) time for E edges, using a binary min-heap
of the edges that leave the tree.

---

Solution: [`prim.mi`](prim.mi) · Tests: [`prim_test.mi`](prim_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
