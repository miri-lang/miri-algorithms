# Centroid decomposition in Miri

A centroid of a tree is a vertex whose removal leaves no piece with more than
half of the tree's vertices. Centroid decomposition (also called centroid
decomposition of a tree) removes a centroid, then does the same to each piece
that remains, until every vertex has been removed. The centroids form a tree of
their own, the centroid tree, whose depth is at most log2 n + 1: each piece on a
path down it is at most half the size of the one above.

The classic use is a nearest-marked-vertex query. Vertices can be marked, and
from any vertex the distance to the nearest mark is asked for. The centroid tree
answers this in logarithmic time, without searching the tree.

Write a class `CentroidDecomposition`. Vertices are numbered `0` to `count - 1`.

- `CentroidDecomposition(adjacency)` decomposes the tree. The tree is given as
  adjacency lists: `adjacency[v]` holds the neighbours of vertex `v`, for the
  vertices `0` to `count - 1` where `count` is the length of `adjacency`. Each
  edge is listed at both of its ends. A tree with no vertices, or lists that do
  not describe one tree on all the vertices, stop the program. The adjacency lists
  are not changed.
- `centroid_parent(vertex)` returns the centroid above `vertex` in the centroid
  tree, or `None` for the top centroid. Exactly one vertex, the centroid of the
  whole tree, has `None`.
- `centroid_depth(vertex)` returns how many centroids lie on the path from the top
  centroid down to `vertex`, counting both ends. The top centroid has depth `1`.
- `mark(vertex)` marks a vertex. Marking a vertex that is already marked changes
  nothing. Marks cannot be removed.
- `nearest_marked(vertex)` returns the number of edges from `vertex` to the
  nearest marked vertex, which is `0` when `vertex` is itself marked. It returns
  `None` when nothing is marked.

A vertex that is not in `0` to `count - 1` stops the program.

Building costs O(n log n) time and space, since each vertex keeps its distance to
each centroid above it. A mark and a query each cost O(log n). Decomposing walks
each piece with its own queue, so a path of 2000 vertices does not exhaust the
call stack.

---

Solution: [`centroid_decomposition.mi`](centroid_decomposition.mi) · Tests: [`centroid_decomposition_test.mi`](centroid_decomposition_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
