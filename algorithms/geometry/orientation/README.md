# Orientation test in Miri

The orientation test says which way three points turn: whether the path from
the first point, to the second, and on to the third bends counter-clockwise,
bends clockwise, or runs straight. It is the basic predicate of computational
geometry. Convex hulls, polygon tests and segment intersection are all built on
it, and it is usually computed as the sign of a cross product, which is twice
the signed area of the triangle the three points span.

Each point is a `Point` with two integer fields, `x` and `y`. The coordinates
must lie within a billion of zero, so that the differences stay within 2
billion and the cross product fits in an `int`. Because the arithmetic is on
integers, the answer is exact, including at the edge of that range.

Write `orientation(first, second, third)`. It returns one of the three cases of
the `Orientation` enum:

- `Orientation.CounterClockwise` when `third` lies to the left of the directed
  line from `first` to `second`;
- `Orientation.Clockwise` when `third` lies to the right of it;
- `Orientation.Collinear` when the three points lie on one line.

A repeated point makes any three points collinear, since two of them then
define no direction. Swapping two of the points reverses the answer, unless
the three are collinear, in which case the answer stays `Collinear`. Cyclic
rotation of the three points keeps the answer. The function takes constant
time and does not change its arguments.

---

Solution: [`orientation.mi`](orientation.mi) · Tests: [`orientation_test.mi`](orientation_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
