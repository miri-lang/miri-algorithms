# Minimum enclosing circle in Miri

The minimum enclosing circle of a set of points is the smallest circle that
contains all of them, with points on its boundary counted as inside. It is also
called the smallest enclosing circle or the bounding circle. Its boundary is
fixed by two or three of the points: two when they are at opposite ends of a
diameter, three when the circle is the one through a triangle that is not
obtuse.

Each point is a `Point` with two integer fields, `x` and `y`. The coordinates
must lie within a billion of zero, so that the integer arithmetic cannot
overflow.

Write `minimum_enclosing_circle(points)`. It returns a `Circle?`, where a
`Circle` has the float fields `centre_x`, `centre_y` and `radius`:

- `None` when there are no points.
- A circle of radius `0` on the point when there is one point. Repeated points
  count once, so a set of equal points also gives radius `0`.
- Otherwise the smallest circle that contains every point. A point is inside
  when it lies within a millionth beyond the boundary, which absorbs rounding
  in the float arithmetic.

The argument `points` is not changed. The answer does not depend on the order
of the points, on translating them, or on turning them a quarter turn about the
origin; only the position of the circle moves with them.

The algorithm is Welzl's, in its iterative form. The points are taken in a
shuffled order, and the circle grows as they are added. A point that falls
outside the circle of the points before it must lie on the boundary of the new
circle, so the circle is rebuilt with that point fixed on its edge, and then
with a second point fixed, and then a third. The shuffle draws its numbers from
a generator with a fixed seed, so the same input always takes the same path and
no randomness comes from the environment. The expected time is linear in the
number of points.

---

Solution: [`minimum_enclosing_circle.mi`](minimum_enclosing_circle.mi) · Tests: [`minimum_enclosing_circle_test.mi`](minimum_enclosing_circle_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
