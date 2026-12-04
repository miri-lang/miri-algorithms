# Unique paths in Miri

Write `unique_paths(blocked)`, which counts the paths across a grid with
obstacles, a problem also called counting lattice paths or grid paths. The
grid is a list of rows of equal length; `blocked[i][j]` is true when the cell
in row i, column j is an obstacle. A path starts at the top-left cell, ends
at the bottom-right cell, moves one cell right or one cell down at each step
and never enters a blocked cell.

- Return the number of such paths as `Some(count)`.
- A grid with no cell, or one whose first or last cell is blocked, has no
  path: the answer is `Some(0)`. A single free cell has one path.
- The count grows quickly: an open 34 x 34 grid has 7219428434016265740
  paths, and an open 34 x 35 grid has more than the largest `int`. Return
  `None` exactly when the count does not fit in an `int`; a cell on the way
  having more paths than fit must not matter when it cannot reach the end.

Use O(rows * columns) time and O(columns) extra space, keeping one row of the
table. The grid passed in is left as it was.

---

Solution: [`unique_paths.mi`](unique_paths.mi) · Tests: [`unique_paths_test.mi`](unique_paths_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
