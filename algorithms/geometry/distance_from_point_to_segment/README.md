# Distance from a point to a segment in Miri

The distance from a point to a segment is the length of the shortest path from
the point to any point of the segment. It answers questions such as how far a
cursor is from a wall, how close a vehicle passes to a road, or whether a point
lies on a boundary. The shortest path is the perpendicular to the segment's
line when the foot of that perpendicular falls within the segment, and otherwise
the path to the nearer end. The point of the segment reached by that path is the
closest point.

Each point is a `Point` with two integer fields, `x` and `y`, and a segment is a
`Segment` with a `start` and a `finish` point. The closest point is a
`FloatPoint` with float fields `x` and `y`. A segment whose two points are equal
is a single point, and its closest point is that point. The coordinates must lie
within a billion of zero so that the dot products fit in an `int`.

Write two functions:

- `closest_point(point, segment)`, which returns the point of the closed
  segment nearest to `point`. When the nearest point is an end of the segment,
  the result is exactly that end.
- `distance_to_segment(point, segment)`, which returns the distance as a float
  from `point` to its closest point on the segment. It is zero when the point
  lies on the segment, including at either end.

A point beyond either end is measured to that end, not to the line through the
segment. The distance does not depend on the direction of the segment, and it is
unchanged when the point and the segment are moved together. The functions take
constant time and do not change their arguments.

---

Solution: [`distance_from_point_to_segment.mi`](distance_from_point_to_segment.mi) · Tests: [`distance_from_point_to_segment_test.mi`](distance_from_point_to_segment_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
