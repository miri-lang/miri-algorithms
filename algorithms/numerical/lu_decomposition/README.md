# LU decomposition in Miri

LU decomposition, also called LU factorisation, writes a square matrix `A` as
the product of a lower triangular matrix `L` and an upper triangular matrix
`U`, after the rows are reordered by a permutation matrix `P`, so that
`P * A = L * U`. Once `A` is factored, a system of equations `A x = b` is
solved by two triangular substitutions, and the factors can be reused for
any number of right-hand sides. The factoring is Gaussian elimination written
down as it goes, and it is the form in which numerical libraries solve dense
systems and compute determinants.

Write the decomposition for the Miri programming language, a statically
typed, natively compiled programming language with first-class GPU
programming. `lu_decomposition(matrix)` takes a square matrix as a list of
rows, each a list of floats, and returns `Result.Ok` holding a
`Factorization` with three fields: `permutation`, the matrix `P`, `lower`,
the matrix `L` with ones on its diagonal and zeros above it, and `upper`, the
matrix `U` with zeros below its diagonal. Use partial pivoting: before each
column is cleared, swap in the row with the largest entry in that column.
Then `P * matrix` equals `lower * upper`, up to rounding.

A singular matrix has no factorization of this kind, and the function returns
`Result.Err` with the message `"the matrix is singular"`. The matrix is
singular when, at some step, the pivot is at most `0.000000000001` times the
largest entry of the matrix in magnitude. A matrix that is not square stops
the program. The input is not changed.

`solve(factors, rhs)` returns the list of floats `x` with `A x = rhs`, using
the factors of `A`. It permutes `rhs` by `P`, substitutes forward through `L`
and backward through `U`. A right side whose length does not match the
matrix stops the program.

Factoring takes O(n³) time and O(n²) space; each solve takes O(n²) time.

---

Solution: [`lu_decomposition.mi`](lu_decomposition.mi) · Tests: [`lu_decomposition_test.mi`](lu_decomposition_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
