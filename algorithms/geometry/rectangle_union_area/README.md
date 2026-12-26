# Area of a union of rectangles in Miri

Given a set of axis-aligned rectangles, the area of their union is the area of
the part of the plane that at least one of them covers. A point covered by
several rectangles counts once. This is also called the rectangle union area,
or the area of the union of rectangles. It is the area a set of overlapping
boxes takes up on a floor plan, when the overlaps are not to be counted twice.

Each rectangle is a `Rectangle` with four integer fields: `left` and `right`
for its vertical edges, and `bottom` and `top` for its horizontal ones. The
edges are integers, and a rectangle is written with `left <= right` and
`bottom <= top`.

Write `rectangle_union_area(rectangles)`. It returns an `int`: the area of the
union, in square units.

- Overlapping rectangles count their shared part once. Nested rectangles add
  nothing beyond the outer one. Identical rectangles count once.
- Rectangles that touch along an edge add their areas, since they share no
  interior. Rectangles that touch only at a corner add theirs too.
- A rectangle with zero width or zero height has no area and is ignored, so a
  set of such rectangles has a union of area `0`.
- No rectangles give `0`.
- A rectangle whose right edge is left of its left edge, or whose top is below
  its bottom, is refused: the program stops.
- `rectangles` is not changed.

The coordinates may be negative, and the area is exact, since every edge is
an integer. The coordinates must be small enough that the area fits in an
`int`.

The algorithm is a sweep. A vertical line moves from left to right and stops
at each left and right edge. Between two stops the rectangles crossing the line
do not change, so the covered height is fixed, and the strip between the stops
adds that height times its width. The heights are the distinct bottom and top
edges, which cut the line into stretches. Each stretch keeps a count of the
rectangles covering it, so a rectangle that starts or ends updates its own
stretches, and the covered height is the total of the stretches with a count
above zero. The time is O(n^2) for n rectangles: sorting the stops takes
O(n log n), and each of the 2n stops updates and scans O(n) stretches. A segment
tree would bring the update to O(log n) and the whole sweep to O(n log n).

---

Solution: [`rectangle_union_area.mi`](rectangle_union_area.mi) · Tests: [`rectangle_union_area_test.mi`](rectangle_union_area_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
