# Polygon clipping in Miri

Clipping a polygon cuts away the part of it that lies outside another polygon,
the clip, and keeps the rest. When the clip is convex, the answer is again a
polygon. This task is called Sutherland-Hodgman clipping after its authors, and
it is the usual way to clip a polygon to a window, to a camera's view volume or
to a convex cell. It is also called polygon clipping against a convex polygon.

Each vertex is a `Point` with two float fields, `x` and `y`, so the new vertices
where an edge crosses the clip can sit between integer points. The subject is
any polygon, given by its vertices in order. The clip is a convex polygon, also
given by its vertices in order.

Write `clip_polygon(subject, clip)`. It returns the vertices of the part of
`subject` that lies inside `clip`, as a `[Point]` in the order of `subject`.

- The subject may run clockwise or counter-clockwise, and may be concave. The
  clip may also run either way; its orientation is normalised first, so the
  result does not depend on it.
- A vertex on the clip's boundary counts as inside, so a subject that touches the
  clip only along an edge clips to a polygon of zero area.
- A subject wholly outside the clip gives an empty list. An empty subject gives
  an empty list.
- A concave subject cut into several pieces is joined along the clip's boundary.
  Its area is right, though the result may contain zero-width bridges between
  the pieces.
- A clip with fewer than three vertices, or one that encloses no area, is
  refused: the program stops.
- `subject` and `clip` are not changed.

The algorithm takes the clip one edge at a time. Cutting the subject by an
edge's line keeps the vertices on the inside of that line. Where an edge of the
subject crosses the line, the crossing is added as a new vertex, found by
interpolating along that edge. After every edge of the clip has been used, the
polygon left is the part inside all of them. Each cut takes time linear in the
polygon, so the whole clip is O(n * m) for a subject of n vertices and a clip of
m vertices.

---

Solution: [`polygon_clipping.mi`](polygon_clipping.mi) · Tests: [`polygon_clipping_test.mi`](polygon_clipping_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
