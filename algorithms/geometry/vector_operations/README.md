# Vector operations in Miri

Vector operations are the arithmetic of points in the plane, read as vectors
from the origin: adding and subtracting them, scaling them, the dot product,
the cross product, lengths, distances and the angle between two vectors. Every
geometry program is built from them. The dot product measures how far two
vectors point the same way; the cross product measures how far one turns from
the other, and its absolute value is the area of the parallelogram the two
vectors span.

A point is a `Point` with two integer fields, `x` and `y`. The coordinates are
integers so that the dot and cross products, the squared lengths and the
squared distances are exact. The coordinates must lie within a billion of zero,
so that every product and sum fits in an `int`. Lengths, distances and angles
are floats.

Write these functions on `Point`:

- `add(first, second)` and `subtract(first, second)`: the componentwise sum,
  and `first` minus `second`, the vector from `second` to `first`.
- `scale(vector, factor)`: each coordinate multiplied by `factor`. A negative
  factor reverses the direction.
- `dot(first, second)`: the sum of the products of the coordinates. It is zero
  exactly when the vectors are perpendicular.
- `cross(first, second)`: the z component of the cross product, `x1 * y2 - y1 * x2`.
  It is positive when `second` lies counter-clockwise from `first`, negative
  when it lies clockwise, and zero when the vectors are parallel. It is
  anti-symmetric: swapping the vectors negates it.
- `squared_length(vector)`, `length(vector)`: the squared length, exact, and
  the length as a float.
- `squared_distance(first, second)`, `distance(first, second)`: the squared
  distance, exact, and the distance as a float.
- `angle_between(first, second)`: the angle between the vectors in radians, from
  `0` to pi, as a float, or `None` when either vector is zero, since a zero
  vector has no direction. The angle is found from the magnitude of the cross
  product and the dot product, so that it stays accurate for vectors that are
  nearly parallel or nearly opposite.

The operations take constant time. The arguments are values and are not changed.

---

Solution: [`vector_operations.mi`](vector_operations.mi) · Tests: [`vector_operations_test.mi`](vector_operations_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
