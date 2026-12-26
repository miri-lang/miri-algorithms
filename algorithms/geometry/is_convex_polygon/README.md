# Convex polygon test in Miri

A polygon is convex when it has no inward dent: every corner bends the same way,
and the whole polygon lies on one side of each of its edges. The test is also
called the convexity check. Given the corners of a polygon in order around its
boundary, decide whether the polygon is convex.

Each corner is a `Point` with two integer fields, `x` and `y`. The coordinates
must lie within a billion of zero, so that every cross product fits in an `int`.
Write `is_convex_polygon(vertices)`, which returns a `bool`. The last corner joins
back to the first. The polygon may be listed clockwise or counter-clockwise.

The edge cases are fixed:

- A corner that lies on a straight run of the boundary, so that the boundary
  continues straight through it, is allowed. The square with a point on one of its
  middle of one side is convex.
- A point repeated in a row is ignored. A repeated point does not hide the
  corner it belongs to, so a dart with a doubled corner is still not convex.
- A list of fewer than three distinct points is not convex, since it encloses no
  area. Neither is a list whose points all lie on one line.
- The vertices must describe a simple polygon, one whose edges do not cross. A
  bowtie is not convex. A star polygon whose edges cross turns the same way at
  every corner, and this test reports it as convex, so such input is outside the
  contract.

The argument `vertices` is never changed.

The test takes the sign of the turn at every corner: the cross product of the two
edges meeting there. The polygon is convex when the turns that are not straight
are all of one sign and there is at least one of them. It runs in O(n) time for n
corners, and keeps a copy of the corners with repeats removed, so it uses O(n)
extra space.

---

Solution: [`is_convex_polygon.mi`](is_convex_polygon.mi) · Tests: [`is_convex_polygon_test.mi`](is_convex_polygon_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
