# Minimum path sum in Miri

Write two functions over a grid of integer costs, given as a list of rows of
equal length. A path starts at the top-left cell, ends at the bottom-right
cell and moves one cell right or one cell down at each step; its sum is the
total of the costs of every cell it visits, both ends included. The problem
is also called the minimum cost path in a grid.

- `minimum_path_sum(grid)` returns the smallest sum of any path, or `None`
  when the grid has no cell (no rows, or rows of no cells).
- `minimum_path(grid)` returns a cheapest path itself, as the list of the
  cells it visits in order, each a `Cell` holding a row and a column counted
  from zero. An empty grid gives an empty list. When several paths are
  cheapest, return the one found by walking back from the bottom-right
  corner and stepping to the cell above whenever it is as cheap as the cell
  to the left.

Costs may be zero or negative. Every partial sum along a path must fit in an
`int`. Both functions take O(rows * columns) time. The sum alone must be
computed in O(columns) extra space, keeping one row of the table; the path
may keep one choice per cell. The grid passed in is left as it was.

---

Solution: [`minimum_path_sum.mi`](minimum_path_sum.mi) · Tests: [`minimum_path_sum_test.mi`](minimum_path_sum_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
