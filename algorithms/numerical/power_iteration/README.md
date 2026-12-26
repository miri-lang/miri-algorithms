# Power iteration in Miri

Power iteration, also called the power method, finds the eigenvalue of a square
matrix with the largest magnitude, and a matching eigenvector. An eigenvector
is a vector that the matrix only stretches: `A v = λ v`, and `λ` is its
eigenvalue. The method is to multiply a vector by the matrix, scale the result
to unit length, and repeat. The vector turns toward the dominant eigenvector,
so after enough steps it is one. It is the basis of PageRank and of many
spectral methods, and it needs nothing but matrix-vector products.

Write `dominant_eigenpair(matrix, tolerance, max_iterations)` for the Miri
programming language, a statically typed, natively compiled programming
language with first-class GPU programming. It takes a square matrix of floats
as a list of rows, a positive `tolerance`, and the largest number of
multiplications to try. It returns `Result.Ok` holding an `Eigenpair`, with
the eigenvalue as `value` and a unit-length eigenvector as `vector`.

Start from a fixed vector with entries `1, 2, ..., n`, so the result is the
same on every run. Each step multiplies the current unit vector by the matrix
and scales the product. Estimate the eigenvalue as the Rayleigh quotient of the
unit vector, which is `v · (A v)`. Accept the pair when every entry of
`A v - λ v` is at most `tolerance` times the larger of one and `|λ|`. Testing
the residual checks the answer itself, not how much the vector moved, so a
rotation, which has no real eigenvector, is never accepted.

A matrix that is not accepted within `max_iterations` multiplications gives
`Result.Err`, with a message saying so. This happens for a rotation, and for
a matrix whose two largest eigenvalues are nearly equal in magnitude, where
the method is slow. The zero matrix has eigenvalue zero. An empty matrix has no
eigenvalue and gives an error. A matrix that is not square, a tolerance that is
not positive and a `max_iterations` below one each stop the program. The
input is not changed.

The method takes O(k n²) time for `k` multiplications of an `n` by `n` matrix,
and O(n) space.

---

Solution: [`power_iteration.mi`](power_iteration.mi) · Tests: [`power_iteration_test.mi`](power_iteration_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
