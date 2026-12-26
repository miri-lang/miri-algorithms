# Setting matrix zeroes in Miri

A matrix is zeroed in whole lines when a single zero in it spreads: every row
and every column that contains a zero becomes entirely zero. This is the
"set matrix zeroes" task, a common exercise for reading and writing a matrix
without losing the information that a later cell still needs.

Write `set_zeroes(matrix)` for the Miri programming language, a statically
typed, natively compiled programming language with first-class GPU
programming. It takes a matrix of integers as a list of rows and returns a new
matrix of the same shape, in which each row and each column that holds a zero
in the input is all zeros. A cell in a row or column with no zero keeps its
value, and a zero stays zero. The matrix `[[1, 1, 1], [1, 0, 1], [1, 1, 1]]`
gives `[[1, 0, 1], [0, 0, 0], [1, 0, 1]]`.

The zeros are all found before any cell is written, so a cell that has just been
zeroed cannot be mistaken for an original zero. The method keeps one flag per
row and one per column, so it uses O(m + n) extra space beyond the copy, and
takes O(m × n) time for an m-by-n matrix.

An empty matrix gives an empty matrix. A matrix without zeros comes back equal
to the input. Rows that do not all have the same length are not a matrix: the
program stops.

---

Solution: [`set_zeroes.mi`](set_zeroes.mi) · Tests: [`set_zeroes_test.mi`](set_zeroes_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
