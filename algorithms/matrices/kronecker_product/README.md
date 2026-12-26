# Kronecker product in Miri

The Kronecker product of two matrices is a larger block matrix. Also called the
tensor product of matrices. Each entry of the first matrix scales a full copy of
the second, and the copies sit in the blocks of the result. It describes a
system made of two independent parts, and it is where the identity
`(A ⊗ B)(C ⊗ D) = (AC) ⊗ (BD)` comes from.

Write `kronecker_product(left, right)` for the Miri programming language, a
statically typed, natively compiled programming language with first-class GPU
programming. Both arguments are matrices of integers written as lists of rows.
An `m` by `n` matrix `A` and a `p` by `q` matrix `B` give the `m * p` by `n * q`
matrix whose entry in row `i * p + k` and column `j * q + l` is
`A[i][j] * B[k][l]`. The result is returned as a new list of rows.

The number of rows of a matrix is the length of the list, and its number of
columns is the length of its first row, zero when it has no rows. The empty
matrix on either side gives the empty matrix. Every row must have the same
length; a ragged matrix stops the program. Neither argument is changed.

Every entry of the result is one product, so the method takes O(m · n · p · q)
time and uses O(m · n · p · q) space for the result.

---

Solution: [`kronecker_product.mi`](kronecker_product.mi) · Tests: [`kronecker_product_test.mi`](kronecker_product_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
