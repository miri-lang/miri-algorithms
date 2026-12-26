# Circumcircle of three points in Miri

The circumcircle of three points is the one circle that passes through all of
them. Its centre is the circumcentre, the point equally far from the three
points, and its radius is that distance. Three points that lie on one line have
no such circle, since a line meets a circle in at most two points. Its
other name is the circumscribed circle of a triangle, through its three vertices.

Each point is a `Point` with two integer fields, `x` and `y`. Every coordinate
must lie within a billion of zero, so that the exact integer arithmetic
behind the test cannot overflow.

Write `circle_through_three_points(first, second, third)`. It returns a
`Circle?`:

- `Some(circle)` when the points are not collinear. A `Circle` has the float
  fields `centre_x`, `centre_y` and `radius`, with a radius that is never
  negative.
- `None` when the three points lie on one line. This includes two of them
  being the same point, and it is decided exactly, in integers, so that nearly
  collinear points are never mistaken for collinear ones.

The centre is found from the two perpendicular bisectors of the sides. The
result does not depend on the order of the three points, and moving all three
moves the circle by the same offset. A right triangle's circle is centred on
the midpoint of its hypotenuse; the centre of an obtuse triangle's circle lies
beyond its longest side.

---

Solution: [`circle_through_three_points.mi`](circle_through_three_points.mi) · Tests: [`circle_through_three_points_test.mi`](circle_through_three_points_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
