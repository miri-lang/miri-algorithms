# Matrix multiplication in Miri

The product of two matrices is the matrix of dot products: the entry in row `i`
and column `j` of `A * B` is the sum of `A[i][k] * B[k][j]` over `k`. It is the
operation behind linear maps, graph path counts and most of linear algebra. It
is associative, `(A * B) * C` equals `A * (B * C)`, and it is not commutative:
`A * B` and `B * A` generally differ, and may not both exist.

Write `multiply(left, right)` for the Miri programming language, a statically
typed, natively compiled programming language with first-class GPU programming.
Both arguments are matrices of integers written as lists of rows. An `m` by `n`
matrix has `m` rows of `n` entries each. The product of an `m` by `n` matrix and
an `n` by `p` matrix is an `m` by `p` matrix, returned as `Result.Ok`.

When the number of columns of `left` differs from the number of rows of `right`,
the product does not exist: the function returns `Result.Err` with a message that
names both sizes. The number of columns of a matrix is the length of its first
row, so the empty matrix has no columns and multiplies only a matrix with no rows.
Every row of a matrix must have the same length; a ragged matrix stops the
program. Neither argument is changed.

The method is the definition itself: three nested loops, one for the row of the
product, one for its column and one for the shared inner index. It runs in
O(m · n · p) time and uses O(m · p) space for the product.

---

Solution: [`matrix_multiplication.mi`](matrix_multiplication.mi) · Tests: [`matrix_multiplication_test.mi`](matrix_multiplication_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
