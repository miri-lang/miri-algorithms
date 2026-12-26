# Bounding box in Miri

The axis-aligned bounding box of a set of points is the smallest rectangle, with
sides parallel to the axes, that contains all of them. It is also called the
minimum bounding rectangle. Boxes are the cheap first test in geometry code:
two shapes whose boxes do not overlap cannot overlap, so the exact and more
expensive test is run only on the pairs whose boxes do.

Each point is a `Point` with two integer fields, `x` and `y`. A box is a
`BoundingBox` with two corners, `min` and `max`, each a `Point`. The box holds
every point with `x` from `min.x` to `max.x` and `y` from `min.y` to `max.y`, the
boundary included. A box whose corners share an `x` or a `y` has zero width or
height, and so zero area: it is degenerate. The coordinates must lie within a
billion of zero, so that every area fits in an `int`. Every quantity here is an
integer, so the answers are exact.

Write these functions:

- `bounding_box(points)`, which returns the box of a list of points as an
  optional `BoundingBox`. The min corner takes the least `x` and least `y` of the
  points, and the max corner the greatest. It returns `None` for an empty list.
  A single point gives a box of zero area, and repeated points do not change it.
- `area(box)`, the width times the height, and `perimeter(box)`, twice the sum of
  the width and height.
- `contains(box, point)`, which is `true` when the point lies inside the box or
  on its boundary.
- `intersection(first, second)`, which returns the box the two boxes share, as an
  optional `BoundingBox`. It is `None` when the boxes are disjoint. Boxes that
  only touch, along an edge or at a corner, share points: their intersection is
  a degenerate box of zero area, and that box is returned, not `None`.

The box of n points is found in O(n) time, and every other function in constant
time. The arguments are not changed.

---

Solution: [`bounding_box.mi`](bounding_box.mi) · Tests: [`bounding_box_test.mi`](bounding_box_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
