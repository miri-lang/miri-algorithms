# Point in polygon in Miri

Decide where a point lies relative to a polygon: inside it, outside it, or on
its boundary. This is also called the point-in-polygon test, and the usual
method for it is ray casting, or the even-odd rule. The polygon is given by its
corners, listed in order around its boundary, and the last corner joins back to
the first.

Each point and corner is a `Point` with two integer fields, `x` and `y`. The
coordinates must lie within a billion of zero, so that every cross product fits
in an `int`. The polygon must be simple: its edges must not cross one another.

Write `point_in_polygon(vertices, point)`. It returns a `Location`, an enum with
three cases:

- `Location.Inside`, when the point is strictly inside the polygon.
- `Location.Outside`, when it is strictly outside.
- `Location.OnBoundary`, when it lies on an edge or is a corner, whichever way
  the polygon is listed. This case is checked first, so a point on the boundary
  is never reported as inside or outside.

The test must be exact, including for points that lie level with a corner. A
point's horizontal line may pass through corners: each corner is counted as lying
below the line, so that a line through a corner crosses its two edges correctly
and a horizontal edge at that height is never counted. A point beyond the end of
an edge, on the same straight line, is outside.

The edge cases are fixed. A list of no corners encloses nothing, so every point is
`Outside`. A list of one or two corners has no interior, only its boundary: a
point at the corner, or on the segment between the two, is `OnBoundary`, and any
other point is `Outside`. The argument `vertices` is never changed.

The test visits each edge once and uses only integer arithmetic, so it runs in
O(n) time for n corners, in constant extra space.

---

Solution: [`point_in_polygon.mi`](point_in_polygon.mi) · Tests: [`point_in_polygon_test.mi`](point_in_polygon_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
