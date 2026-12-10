# Euclidean minimum spanning tree in Miri

The Euclidean minimum spanning tree joins a set of points in the plane with
line segments so that every point is connected and the total length of the
segments is as small as possible. Without a cycle, a set of `n` points needs
`n - 1` segments. It is the minimum spanning tree of the complete graph on the
points, with each segment weighing its length. This task is also known as the
minimum spanning tree of points.

Each point is a `Point` with two integer fields, `x` and `y`. The weight of
the segment between two points is the squared distance between them,
`(x1 - x2)^2 + (y1 - y2)^2`, which keeps every weight a whole number. Squaring
keeps the order of the lengths, so the tree found is the same as the one for
true lengths. The total is the sum of squared lengths. The coordinates must lie
within a billion of zero so that the squares fit in an `int`.

Write `minimum_spanning_tree(points)`. It returns a `SpanningTree` with two
fields:

- `edges`, the `n - 1` edges of a minimum spanning tree, each a `TreeEdge` with
  `parent` and `child`, the indexes of its two points in `points`, and
  `weight`, its squared length.
- `total_weight`, the sum of the weights of those edges.

Repeated points are joined at weight `0`. A list of no points, or of one
point, gives a tree with no edges and total weight `0`. Among segments of equal
length, any choice that keeps the total least is correct. The argument
`points` is not changed.

The tree is built by Prim's algorithm on the complete graph. Each point keeps
its nearest point already in the tree, and each round adds the point nearest
to the tree. This takes O(n^2) time, which suits a complete graph better than
a heap would.

---

Solution: [`minimum_spanning_tree_of_points.mi`](minimum_spanning_tree_of_points.mi) · Tests: [`minimum_spanning_tree_of_points_test.mi`](minimum_spanning_tree_of_points_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
