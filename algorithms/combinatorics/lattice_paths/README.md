# Lattice paths in Miri

A monotone lattice path goes from the corner (0, 0) of a grid to the opposite
corner by unit steps to the right and up, so it has `columns` steps to the
right and `rows` steps up. Also called grid paths. Write
`grid_path_count(columns, rows)`, `paths_avoiding(columns, rows, blocked)` and
`paths_below_diagonal(right, up)`, each returning the count as an optional:
`None` when it does not fit in an `int`.

- `grid_path_count(columns, rows)` returns the number of paths across an open
  grid, C(columns + rows, columns), the binomial coefficient. It is computed
  with the multiplicative formula, not by filling a table, and `columns` and
  `rows` must not be negative. `grid_path_count(33, 33)` is 7219428434016265740,
  and `grid_path_count(34, 33)` is `None`.
- `paths_avoiding(columns, rows, blocked)` returns the number of paths from
  (0, 0) to (`columns`, `rows`) that pass through none of the points in
  `blocked`, a list of `(column, row)` pairs. Fill a table of counts point by
  point: a point's count is the count of the point below it plus the count of
  the point to its left, and a blocked point counts 0. Points outside the grid
  are ignored; a blocked start or finish gives 0.
- `paths_below_diagonal(right, up)` returns the number of paths from (0, 0) to
  (`right`, `up`) that never rise above the diagonal: every point (c, r) on the
  path has r <= c. The answer is 0 when `up` is greater than `right`. For
  `right` = `up` = n these are the Catalan numbers, and C(35) = 3116285494907301262
  is the largest that fits, so `paths_below_diagonal(36, 36)` is `None`.
- Every argument for the sizes must not be negative; a negative one stops the
  program.
- Cost: O(min(columns, rows)) multiplications for the open grid; O(columns *
  rows) for the table of the other two.

---

Solution: [`lattice_paths.mi`](lattice_paths.mi) · Tests: [`lattice_paths_test.mi`](lattice_paths_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
