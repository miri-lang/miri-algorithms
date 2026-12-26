# Rotating a matrix by quarter turns in Miri

Turning a grid through right angles is how a printed table or a game board is
read from another side. A quarter turn clockwise moves the first column of a
matrix to become its top row, read from the bottom up. Also called rotating a
matrix by 90 degrees. Four quarter turns bring every entry back to where it
started, so the number of turns matters only modulo four.

Write `rotate_by_quarter_turns(matrix, turns)` for the Miri programming language,
a statically typed, natively compiled programming language with first-class GPU
programming. The matrix is a list of rows of any element type, and `turns` is
any integer: a positive count turns the matrix clockwise, a negative count turns
it counter-clockwise, and the count is reduced modulo four, so `-1` and `3` give
the same result. The matrix may be any rectangle, and a rotated matrix has its
rows and columns swapped. The function returns the rotated matrix as a new list
of rows.

The empty matrix stays empty whatever the count. Every row must have the same
length; a ragged matrix stops the program, even when the count is zero. The
input is not changed.

Each clockwise turn reads every column from the bottom up, so the work is one
visit to each entry for each turn, at most three turns. The method runs in
O(m · n) time and uses O(m · n) space for the rotated copies.

---

Solution: [`rotate_by_quarter_turns.mi`](rotate_by_quarter_turns.mi) · Tests: [`rotate_by_quarter_turns_test.mi`](rotate_by_quarter_turns_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
