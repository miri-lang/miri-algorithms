# Maximal square in Miri

Write `maximal_square(grid)`, which finds the largest square made only of
filled cells in a grid, a problem also called the largest square submatrix of
ones. The grid is a list of rows of equal length; `grid[i][j]` is true when
the cell in row i, column j is filled.

- Return a `Square` holding the row and the column of the square's top-left
  cell, both counted from zero, and the length of its side.
- Of several largest squares, return the one that comes first reading the
  grid row by row.
- When no cell is filled, the empty grid included, return the square of size
  0 at row 0, column 0.

Use O(rows * columns) time and O(columns) extra space, keeping one row of the
table. The grid passed in is left as it was.

---

Solution: [`maximal_square.mi`](maximal_square.mi) · Tests: [`maximal_square_test.mi`](maximal_square_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
