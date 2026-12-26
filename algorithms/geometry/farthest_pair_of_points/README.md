# Farthest pair of points in Miri

Given a set of points in the plane, find the two points farthest apart. The
distance between them is the diameter of the set. This task is solved by
rotating calipers over the convex hull: the farthest pair are always corners of
the hull, and a pair of calipers turns around the hull, one edge at a time,
tracking the corner farthest from each edge.

Each point is a `Point` with two integer fields, `x` and `y`. Every coordinate
must lie within a billion of zero, so that the squares fit in an `int`. The
distance is compared squared, `(x1 - x2)^2 + (y1 - y2)^2`, which keeps every
comparison exact.

Write `farthest_pair(points)`. It returns a `FarthestPair?` with three fields:

- `first` and `second`, the two points of the pair;
- `squared_distance`, the squared distance between them.

With fewer than two points there is no pair, and the result is `None`. Copies
of one point form a pair at squared distance `0`. When several pairs are
equally far apart, any one of them may be returned. The argument `points` is
not changed.

The cost is O(n log n): the hull is built by sorting, and the calipers then
take O(h) time for h corners.

---

Solution: [`farthest_pair_of_points.mi`](farthest_pair_of_points.mi) · Tests: [`farthest_pair_of_points_test.mi`](farthest_pair_of_points_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
