# Polygon centroid in Miri

The centroid of a polygon is the centre of mass of the region it encloses, as
if the region were a thin plate of uniform density: the point where the plate
would balance. It is also called the centre of area or the geometric centre.
The polygon's corners are listed in order around its boundary, and the last
corner joins back to the first.

Each corner is a `Point` with two integer fields, `x` and `y`. The coordinates
must lie within a billion of zero. The centroid is a `Centroid` with two float
fields, `x` and `y`.

Write `polygon_centroid(vertices)`. It returns the centroid of the region,
weighted by area, as a `Centroid?`:

- A rectangle's centroid is its middle. A triangle's centroid is the mean of
  its three corners.
- For a polygon that is not convex, such as an L-shape, the centroid is the
  average of the pieces' centroids weighted by their areas.
- The result does not depend on which way the corners run, clockwise or
  counter-clockwise, and it moves with the polygon under a translation or a
  turn.

The edge cases are fixed. A polygon with no area gives `None`: a list of fewer
than three corners, corners that lie on one line, and a polygon whose two
lobes cancel, such as a bowtie that crosses itself. A corner repeated in a row,
or lying on a straight run of the boundary, does not change the answer. The
polygon is assumed not to cross itself; for such a polygon the result is not
the centre of any region. The argument `vertices` is never changed.

The computation runs in O(n) time for n corners, in constant extra space. Each
triangle fanned from the first corner contributes its centroid weighted by its
signed area. Each signed area is an exact integer; the weighted sums and the
averages are floating-point, so the results are accurate to rounding.

---

Solution: [`polygon_centroid.mi`](polygon_centroid.mi) · Tests: [`polygon_centroid_test.mi`](polygon_centroid_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
