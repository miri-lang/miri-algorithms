# Segment intersection in Miri

The segment intersection test decides whether two line segments in the plane
meet, and how. It is the segment crossing test of computational geometry, and
it underlies polygon overlap checks, route conflicts and map labelling. Two
closed segments meet in one of four ways: they cross at a point interior to
both, they touch at a single point that is an endpoint of at least one of them,
they overlap along a stretch of a common line, or they are disjoint.

Each point is a `Point` with two integer fields, `x` and `y`, and a segment is
a `Segment` with a `start` and a `finish` point. Equal endpoints make a segment
that is a single point. The coordinates must lie within a billion of zero, so
that every cross product fits in an `int`. Because the arithmetic is on
integers, the answer is exact.

Write two functions:

- `segment_contact(first, second)`, which returns the kind of contact as a
  `Contact`: `Disjoint`, `Touching`, `Crossing` or `Overlapping`. `Touching`
  is a single common point that is an endpoint of at least one segment, so a
  T-junction and two segments meeting end to end are both touching. `Overlapping`
  is a common stretch of positive length, which needs the segments to be
  collinear.
- `segments_intersect(first, second)`, which returns `true` when the segments
  have any point in common, whatever the contact.

Both are symmetric: swapping the two segments, or reversing the ends of either,
leaves the answer unchanged. Two equal points touch. A point lying on a segment
touches it, and a point beside a segment, or on its line beyond the end, does
not. Segments on lines that meet outside both of them are disjoint. The
functions take constant time and do not change their arguments.

---

Solution: [`segment_intersection.mi`](segment_intersection.mi) · Tests: [`segment_intersection_test.mi`](segment_intersection_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
