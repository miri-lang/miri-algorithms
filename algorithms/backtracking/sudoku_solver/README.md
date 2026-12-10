# Sudoku solver in Miri

Write `solve_sudoku(grid)`, which fills in a Sudoku puzzle by backtracking.

- `grid` is 9 rows of 9 integers: 0 for an empty cell, or a given digit from
  1 to 9.
- Return the grid with every empty cell filled, so that each row, each
  column and each of the nine 3 by 3 boxes holds every digit from 1 to 9
  exactly once and every given stays where it is. Return `None` when that
  cannot be done, including when the givens already repeat a digit in a row,
  a column or a box.
- When the puzzle has several solutions, return the first in this order:
  fill the empty cells in reading order, top row first and left to right,
  each with the smallest digit that leads to a solution. The empty grid
  therefore starts `1 2 3 4 5 6 7 8 9` and a solved grid comes back as it is.
- Decide whether a digit fits a cell in O(1) by keeping, for every row,
  column and box, which digits it already holds. Leave the caller's grid
  unchanged.

---

Solution: [`sudoku_solver.mi`](sudoku_solver.mi) · Tests: [`sudoku_solver_test.mi`](sudoku_solver_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
