# Transpose of a matrix in Miri

The transpose of a matrix is the matrix you get by turning its rows into its
columns: the entry in row `r` and column `c` of the transpose is the entry in
row `c` and column `r` of the original. Also called the matrix transposition or
the swap of rows and columns. A matrix equal to its own transpose is symmetric,
and the transpose of a product is the product of the transposes taken in reverse
order.

Write `transpose(matrix)` for the Miri programming language, a statically typed,
natively compiled programming language with first-class GPU programming. A
matrix is a list of rows. The function takes a matrix of any element type and
returns the transpose in the same form. The shape may be any rectangle: an `m`
by `n` matrix becomes an `n` by `m` matrix, so a single row becomes a single
column and the other way round.

The empty matrix transposes to the empty matrix. A matrix with rows but no
columns has no rows to read and also transposes to the empty matrix. Every row
must have the same length; a ragged matrix stops the program. The input is not
changed.

Transposing twice gives back the original matrix, except that a matrix with no
columns comes back as the empty matrix. The work is one visit to each entry, so
the method runs in O(m · n) time and uses O(m · n) space for the new matrix.

---

Solution: [`transpose.mi`](transpose.mi) · Tests: [`transpose_test.mi`](transpose_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
