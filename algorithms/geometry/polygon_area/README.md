# Polygon area in Miri

The area enclosed by a polygon given by its corners, also called the shoelace
formula or the surveyor's formula. The corners are listed in order around the
polygon, and the last corner joins back to the first. The area needs no
triangulation: it is a sum over the corners alone.

Each corner is a `Point` with two integer fields, `x` and `y`. The coordinates
must lie within a billion of zero, so that every cross product fits in an
`int`.

Write three functions:

- `twice_signed_area(vertices)` returns twice the signed area as an `int`. It is
  positive when the corners run counter-clockwise and negative when they run
  clockwise. Doubling keeps the result exact, because the area of a polygon with
  integer corners is a whole number or a half of one.
- `area(vertices)` returns the area as a `float`: half the absolute value of the
  signed area.
- `orientation(vertices)` returns `Orientation.CounterClockwise`,
  `Orientation.Clockwise`, or `Orientation.Degenerate` when the signed area is
  zero.

The edge cases are fixed. A list of fewer than three corners has no area: the
signed area is `0`, the area `0.0`, and the orientation `Degenerate`. Collinear
corners, which enclose nothing, give the same answer. A corner repeated in a row,
and a corner lying on a straight run of the boundary, add nothing to the area.
A polygon that crosses itself has no single area, so the signed sum over its
loops is returned instead: a bowtie, whose two lobes turn in opposite
directions, has signed area `0`. The argument is never changed.

The sum runs in O(n) time for n corners, in constant extra space.

---

Solution: [`polygon_area.mi`](polygon_area.mi) · Tests: [`polygon_area_test.mi`](polygon_area_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
