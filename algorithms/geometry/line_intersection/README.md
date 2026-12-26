# Line intersection in Miri

The intersection of two lines is the point they share, found from the two
lines' equations. It is the basic step of many geometry programs: a polygon
edge is clipped against a line, a ray is traced to a wall, two roads are
extended until they meet. Lines that are parallel share no point, and lines that
coincide share every point, so neither has a single intersection.

A line is given by two distinct points on it, each a `Point` with two integer
fields, `x` and `y`. The line runs without end in both directions, so the
intersection may lie beyond the points that define the lines. The coordinates
must lie within a billion of zero, so that the products used fit in an `int`.
Whether two lines are parallel is decided on the integers, so it is exact. The
intersection point itself is a float, so it is approximate.

Write `line_intersection(first, second)`, which takes two `Line` values with
`start` and `finish` points and returns either a `FloatPoint`, with float fields
`x` and `y`, or `None`:

- It returns the point where the lines meet.
- It returns `None` when the lines are parallel, and also when they coincide,
  since then they have no single point of intersection.
- It stops the program when either line is given by two equal points, which do
  not determine a line.

Any vertical or horizontal line is handled like any other. The order of the two
points on a line, and the order of the two lines, does not change the answer.
The function takes constant time and does not change its arguments.

---

Solution: [`line_intersection.mi`](line_intersection.mi) · Tests: [`line_intersection_test.mi`](line_intersection_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
