# Convex hull (Graham scan) in Miri

The convex hull of a set of points in the plane is the smallest convex polygon
that contains all of them. Its corners are the hull vertices. Graham's scan,
published by Ronald Graham in 1972, finds them by sorting the other points by
angle around the lowest point and then walking them with a stack.

Each point is a `Point` with two integer fields, `x` and `y`. Every coordinate
must lie within a billion of zero, so that the products used to test turns fit
in an `int`. The angles are never computed: the order is given by a cross
product, which keeps the answer exact.

Write `convex_hull(points)`. It returns a `[Point]`:

- its corners only, each once, in counter-clockwise order;
- starting at the lowest corner: the one with the least `y`, and among those
  the least `x`.

Boundary convention: a point that lies on an edge between two corners is not a
corner, and it is left out. So all the points of a straight line give just its
two ends, and a point in the interior is left out too. Repeated points count
once.

Edge cases: an empty list gives an empty hull; one point, or copies of one
point, gives that point alone; two distinct points are both corners, the lower
one first. The argument `points` is not changed.

The cost is O(n log n), dominated by the sort by angle.

---

Solution: [`convex_hull_graham_scan.mi`](convex_hull_graham_scan.mi) · Tests: [`convex_hull_graham_scan_test.mi`](convex_hull_graham_scan_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
