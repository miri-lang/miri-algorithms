# Convex hull (gift wrapping) in Miri

The convex hull of a set of points in the plane is the smallest convex polygon
that contains all of them. Its corners are the hull vertices. Gift wrapping,
also called Jarvis's march after R. A. Jarvis, who described it in 1973, finds
them one corner at a time, the way a string is wrapped around a parcel.

Each point is a `Point` with two integer fields, `x` and `y`. Every coordinate
must lie within a billion of zero, so that the products used to test turns fit
in an `int`.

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

From each corner, the next corner is the point that every other point lies on
or left of. Each step scans all the points, so the cost is O(nh) for `n` points
and `h` corners. That beats sorting when the hull has few corners, and is worse
when most points are corners.

---

Solution: [`convex_hull_gift_wrapping.mi`](convex_hull_gift_wrapping.mi) · Tests: [`convex_hull_gift_wrapping_test.mi`](convex_hull_gift_wrapping_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
