# Pick's theorem in Miri

Count the lattice points of a polygon without visiting them. A lattice point has
whole-number coordinates. For a simple polygon whose corners are lattice points,
Pick's theorem fixes the area by the lattice points it encloses: with `I` points
strictly inside and `B` points on its boundary, the area is `I + B / 2 - 1`. The
theorem is also called Pick's formula, and read the other way it gives the
interior count from the area and the boundary count.

Each corner is a `Point` with two integer fields, `x` and `y`. The coordinates
must lie within a billion of zero. The corners are listed in order around the
polygon, and the last joins back to the first. The polygon must not cross itself.

Write `lattice_points(vertices)`. It returns a `LatticeCount?`, a struct with two
fields:

- `interior`, the number of lattice points strictly inside the polygon.
- `boundary`, the number of lattice points on its boundary, corners included.

The boundary count is the sum, over the edges, of the lattice points each edge
holds before its end. An edge whose coordinate differences are `dx` and `dy`
holds `gcd(|dx|, |dy|)` of them, so the whole count follows from the gcd of each
edge. The interior count then follows from the area as `(2A - B + 2) / 2`, where
`2A` is twice the area, taken from the shoelace sum.

The edge cases are fixed. A polygon with no area gives `None`: a list of fewer
than three corners, and corners that all lie on one line. Repeated corners and
corners lying on a straight edge are allowed, and they do not change the counts.
The argument `vertices` is never changed.

The computation takes O(n log C) time for n corners with coordinates up to C, for
the gcds, and constant extra space.

---

Solution: [`picks_theorem.mi`](picks_theorem.mi) · Tests: [`picks_theorem_test.mi`](picks_theorem_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
