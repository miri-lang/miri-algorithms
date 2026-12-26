# Zig-zag diagonal order of a matrix in Miri

The zig-zag order of a matrix, also called diagonal traverse, reads it along its
diagonals, the lines of cells that run from the top-right towards the
bottom-left, and changes direction at each one. An anti-diagonal is the set of
cells whose row plus column is the same number, so each anti-diagonal is one
diagonal line of the matrix.

Write `diagonal_order(matrix)` for the Miri programming language, a statically
typed, natively compiled programming language with first-class GPU
programming. It takes a matrix as a list of rows, of any element type, and
returns its elements in zig-zag order, starting at the top-left corner. The
first diagonal is the top-left cell alone. The second runs down and to the
left, from the top-right end to the bottom-left end. The third runs up and to
the right, and the directions alternate from there: a diagonal whose row plus
column is even is read up and to the right, and an odd one down and to the
left. The matrix `[[1, 2, 3], [4, 5, 6], [7, 8, 9]]` gives `[1, 2, 4, 7, 5, 3, 6,
8, 9]`.

The same program also returns the plain anti-diagonals: `anti_diagonals(matrix)`
is a list of lists, where element `d` holds the cells whose row plus column is
`d`, in order of increasing row. For the matrix above it gives `[[1], [2, 4],
[3, 5, 7], [6, 8], [9]]`.

An empty matrix, and a matrix whose rows are all empty, gives an empty result.
Rows that do not all have the same length are not a matrix: the program stops.
The matrix is not changed.

Each cell is visited once, so the walk takes O(m × n) time for an m-by-n matrix,
and the result takes O(m × n) space.

---

Solution: [`diagonal_order.mi`](diagonal_order.mi) · Tests: [`diagonal_order_test.mi`](diagonal_order_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
