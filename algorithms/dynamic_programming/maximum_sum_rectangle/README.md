# Maximum sum rectangle in Miri

Also called the maximum sum submatrix problem. Write
`maximum_sum_rectangle(grid)`, where `grid[r][c]` is the integer in row `r`
and column `c`. Return `Some(Rectangle)` for the rectangle of adjacent cells
whose values add up to the most: its `sum`, and the inclusive bounds of its
rows (`top` to `bottom`) and columns (`left` to `right`), counted from zero.

- A rectangle is at least one cell. Values may be negative; when every value
  is negative, the answer is the largest single cell.
- When several rectangles share the largest sum, any one of them may be
  returned.
- A grid with no rows, or with rows that have no cells, has no rectangle and
  returns `None`.
- Every row must have the same length; otherwise the program stops.
- Use dynamic programming, in O(rows^2 * columns) time for a grid of `rows`
  rows and `columns` columns, rather than checking every rectangle.

---

Solution: [`maximum_sum_rectangle.mi`](maximum_sum_rectangle.mi) · Tests: [`maximum_sum_rectangle_test.mi`](maximum_sum_rectangle_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
