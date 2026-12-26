# Triangle properties in Miri

A triangle is fixed by its three corners. From them come its area, its
perimeter, and its shape: whether two of its sides are equal, and whether its
largest angle is acute, right or obtuse. The shape by sides is also called the
triangle's classification by sides, and the one by angles its classification
by angles.

Each corner is a `Point` with two integer fields, `x` and `y`. Every coordinate
must lie within 10^8 of zero, so that the squared side lengths and their sums
fit in an `int`.

Write `triangle_properties(first, second, third)`. It returns a
`TriangleProperties?`:

- `None` when the three points lie on one line. This includes two of them being
  the same point, since such points enclose no area. The test is exact.
- Otherwise a `TriangleProperties` with four fields:
  - `twice_area`, an `int` exactly twice the area, the absolute value of the
    cross product of two sides.
  - `perimeter`, a float: the sum of the three side lengths.
  - `side_shape`, a `SideShape`: `Isosceles` when two sides are equal, or
    `Scalene` when all three differ.
  - `angle_shape`, an `AngleShape`: `Acute` when the largest angle is less than
    a right angle, `Right` when it is exactly one, and `Obtuse` when it is more.

No triangle with integer corners is equilateral: its area would be an irrational
multiple of the square root of 3, which an integer twice-area cannot be. So
`SideShape` has no variant for it.

The angle shape is decided from the squared side lengths, with no square
roots: the side opposite the largest angle is the longest, and it is compared
with the other two together. It exceeds them for an obtuse angle, equals them
for a right angle, and falls short of them for an acute one. This is exact, so
a triangle one unit away from a right angle is classed correctly.

The result does not depend on the order of the corners, on moving the triangle,
or on turning it a quarter turn about the origin.

---

Solution: [`triangle_properties.mi`](triangle_properties.mi) · Tests: [`triangle_properties_test.mi`](triangle_properties_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
