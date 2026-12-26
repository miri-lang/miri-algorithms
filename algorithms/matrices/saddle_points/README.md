# Saddle points of a matrix in Miri

A saddle point of a matrix is a cell that is the largest value in its row and
the smallest value in its column, so that it is a minimum along one direction
and a maximum along the other, like the middle of a horse's saddle. It is also
called a minimax point. A game with a saddle point has a pure
optimal strategy for both players, which is why the cells are worth finding.

Write `saddle_points(matrix)` for the Miri programming language, a statically
typed, natively compiled programming language with first-class GPU
programming. It takes a matrix of integers as a list of rows and returns the
position of every saddle point as a `(row, column)` tuple, in row-major order:
the top row first, and left to right within a row. The matrix `[[1, 2, 3], [4,
5, 6], [7, 8, 9]]` has one saddle point, `(0, 2)`, the value 3.

Ties count. A cell is a saddle point when it equals the largest value of its row
and the smallest value of its column, even if other cells in its row or column
share that value, so a matrix of equal values has a saddle point in every cell.
A matrix with no saddle point gives an empty list, and so does an empty matrix.
Rows that do not all have the same length are not a matrix: the program stops.
The matrix is not changed.

The largest value of each row and the smallest of each column are found once,
so the matrix is read in O(m × n) time for an m-by-n matrix, with O(m + n)
extra space for those extremes.

---

Solution: [`saddle_points.mi`](saddle_points.mi) · Tests: [`saddle_points_test.mi`](saddle_points_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
