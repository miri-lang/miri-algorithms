# Parallel matrix multiplication in Miri

Matrix multiplication multiplies an m-by-n matrix `A` by an n-by-p matrix `B`
to give an m-by-p matrix `C`, where entry (i, j) of `C` is the dot product of
row i of `A` with column j of `B`: the sum over k of `A[i][k] * B[k][j]`. It is
also called the matrix product, and the parallel formulation computes every
entry of `C` at once. Write it in the Miri programming language, a statically
typed, natively compiled programming language with first-class GPU programming.

Write `multiply(left, right)`, where both matrices are lists of rows of
floating-point numbers:

- It returns the product as a list of rows: row `i` of the result has `p`
  entries, and the result has `m` rows.
- It returns an error when the left matrix has a different number of columns
  from the number of rows of the right matrix, since the product is then
  undefined. The message names both counts.
- The number of columns of a matrix is the length of its first row, so a
  matrix with no rows has no columns and multiplies only a matrix with no
  rows. Every row of a matrix must have the same length; a ragged matrix stops
  the program.
- Neither matrix is changed.

The product is not commutative: `A * B` and `B * A` generally differ, though
both are defined only for particular shapes. It is associative, so
`(A * B) * C` and `A * (B * C)` agree.

Every entry of `C` is independent of every other entry: it reads one row of
`A` and one column of `B`, and writes nothing that another entry reads. So
all m times p entries can be computed at once, one per pass of a two-dimensional
loop over the row and column of the result. Each pass writes only its own slot
of a flat, row-major buffer, and the list of rows is cut from that buffer once
every pass has finished.

---

Solution: [`matrix_multiplication.mi`](matrix_multiplication.mi) · Tests: [`matrix_multiplication_test.mi`](matrix_multiplication_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
