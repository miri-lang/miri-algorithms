# Matrix inverse in Miri

The inverse of a square matrix `A` is the matrix `B` that undoes it: `A * B`
and `B * A` are the identity matrix. Inverses are written `A⁻¹`. Solving a
system of equations is usually cheaper than forming an inverse, but the
inverse is what a formula needs, and it is the natural way to show that a
matrix is invertible: it is invertible exactly when it is not singular.

Write `inverse(matrix)` for the Miri programming language, a statically typed,
natively compiled programming language with first-class GPU programming. It
takes a square matrix of floats as a list of rows and returns `Result.Ok`
holding its inverse in the same form. The method is Gauss-Jordan elimination:
the matrix is placed beside the identity, and each column is cleared above and
below the diagonal, not only below it, while the same row operations are applied
to the identity. When the left half has become the identity, the right half is
the inverse. Use partial pivoting: before each column is cleared, swap in the
row with the largest entry in that column.

A singular matrix has no inverse, and the function returns `Result.Err` with
the message `"the matrix is singular"`. The matrix is singular when, at some
step, the pivot is at most `0.000000000001` times the largest entry of the
matrix in magnitude; the bound is relative, so the answer does not depend on
the units. The inverse of an empty matrix is the empty matrix. A matrix that is
not square stops the program. The input is not changed.

The method runs in O(n³) time for an `n` by `n` matrix, and uses O(n²) space.

---

Solution: [`matrix_inverse.mi`](matrix_inverse.mi) · Tests: [`matrix_inverse_test.mi`](matrix_inverse_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
