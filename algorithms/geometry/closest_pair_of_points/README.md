# Closest pair of points in Miri

Given a set of points in the plane, find the two points nearest to each other.
This task is also called the closest pair problem. It is solved here by divide
and conquer: the points are split in two by x, the closest pair within each
half is found recursively, and the pairs that straddle the dividing line are
checked only among the few points near it.

Each point is a `Point` with two integer fields, `x` and `y`. Every coordinate
must lie within a billion of zero, so that the squares fit in an `int`. The
distance is compared squared, `(x1 - x2)^2 + (y1 - y2)^2`, which keeps every
comparison exact.

Write `closest_pair(points)`. It returns a `ClosestPair?` with three fields:

- `first` and `second`, the two points of the pair;
- `squared_distance`, the squared distance between them.

With fewer than two points there is no pair, and the result is `None`. Repeated
points form a pair at squared distance `0`. When several pairs are equally
close, any one of them may be returned. The argument `points` is not changed.

The cost is O(n log n): one sort by x, then a merge by y on the way back up the
recursion.

---

Solution: [`closest_pair_of_points.mi`](closest_pair_of_points.mi) · Tests: [`closest_pair_of_points_test.mi`](closest_pair_of_points_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
