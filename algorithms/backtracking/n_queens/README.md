# N-queens in Miri

Write `n_queens(n)`, which returns every way to place n queens on an n by n
chessboard so that no two of them attack each other, and `n_queens_count(n)`,
which returns how many there are. The puzzle is also called the eight queens
puzzle, after its classic size.

- Two queens attack each other when they share a row, a column or a diagonal,
  so a solution has one queen in every row. Describe a solution by the column
  of the queen in each row, from the top row down, columns numbered from zero:
  for n = 4 the solutions are `[1, 3, 0, 2]` and `[2, 0, 3, 1]`.
- Return the solutions in lexicographic order, each exactly once. Mirror
  images and rotations of a solution are different solutions.
- n = 0 has one solution, the empty list; n = 2 and n = 3 have none, and so
  does a negative n.
- Search by backtracking, row by row, and decide whether a square is free in
  O(1) by remembering which columns and diagonals are taken. Counting must
  not build the solutions.

---

Solution: [`n_queens.mi`](n_queens.mi) · Tests: [`n_queens_test.mi`](n_queens_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
