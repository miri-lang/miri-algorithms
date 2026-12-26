# Point in convex polygon in Miri

Decide where a point lies relative to a convex polygon: inside it, outside it,
or on its boundary, by a binary search over the corners rather than a check of
every edge. It is the convex case of the point-in-polygon test, and it is the
query that a convex hull is built to answer quickly. The polygon is given by its
corners, listed in order around its boundary, and the last corner joins back to
the first.

Each point and corner is a `Point` with two integer fields, `x` and `y`. The
coordinates must lie within a billion of zero, so that every cross product fits
in an `int`.

Build the polygon once with `ConvexPolygon(vertices)`. The constructor does the
work that does not depend on the query, and then the class answers any number of
points through its method `locate(point)`, which returns a `Location`, an enum
with three cases:

- `Location.Inside`, when the point is strictly inside the polygon.
- `Location.Outside`, when it is strictly outside.
- `Location.OnBoundary`, when it lies on an edge or is a corner.

The corners may be listed clockwise or counter-clockwise, and the answer is the
same either way. Corners that lie on a straight edge are allowed wherever they
fall, including the first three corners and the last three, so the polygon may
have a corner at the midpoint of a side. Repeated corners are allowed too. A
point on the line of an edge but beyond its end is outside.

The conditions on the input are these. The polygon must be convex, which the
class does not check: for a polygon that is not convex the answers are not
defined. A polygon with no area, whether fewer than three corners or corners
that all lie on one line, has only a boundary, as in the point-in-polygon task:
`locate` answers `OnBoundary` for a point on a segment between consecutive
corners and `Outside` for any other point. The argument `vertices` is never
changed.

The method fans the polygon out from one of its corners. The rays from that
corner to the other corners are in angular order, so a binary search finds the
triangle that the point's ray falls in, and one cross product against that
triangle's far edge settles the answer. The constructor prepares the fan: the
direction of travel is the sign of the signed area, computed exactly in
integers, and the repeated corners and the corners on a straight edge are
dropped, so that every ray from the fan's corner is distinct.

Preparing a polygon takes O(n) time for n corners, once. Each `locate` then takes
O(log n) time. The class keeps O(n) space for the corners.

---

Solution: [`point_in_convex_polygon.mi`](point_in_convex_polygon.mi) · Tests: [`point_in_convex_polygon_test.mi`](point_in_convex_polygon_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
