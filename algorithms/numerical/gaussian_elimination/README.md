# Gaussian elimination in Miri

Gaussian elimination, also called row reduction, solves a system of linear
equations: find the unknowns `x` for which `A x = b`, where `A` is a square
matrix of coefficients and `b` a list of right-hand sides. Each equation is
combined with the others to remove one unknown at a time until the matrix is
triangular, and the unknowns are then read off from the bottom up. It is the
standard way to solve a dense system on a computer, and the same elimination
underlies the determinant and the matrix inverse.

Write `solve(matrix, rhs)` for the Miri programming language, a statically
typed, natively compiled programming language with first-class GPU
programming. It takes the `n` by `n` matrix as a list of `n` rows, each a list
of `n` floats, and the right-hand side as a list of `n` floats. It returns
`Result.Ok` holding the solution as a list of floats, one for each unknown in
order. Use partial pivoting: before each column is cleared, swap in the row
with the largest entry in that column, so that the division never uses a small
pivot.

A system with no unique solution is an error, returned as `Result.Err` with
the message `"the matrix is singular"`. The matrix is singular when, at some
step, the pivot is at most `0.000000000001` times the largest entry of the
matrix in magnitude; that bound is relative, so the answer does not depend on
the units of the equations. A near-singular system that stays above the bound
is solved, though its answer can be inaccurate. An empty system, with no
equations, has the empty solution. A matrix that is not square, or that does
not have one row per value of `rhs`, stops the program. The arguments are not
changed.

The elimination runs in O(n³) time and O(n²) space for the copy it works on.

---

Solution: [`gaussian_elimination.mi`](gaussian_elimination.mi) · Tests: [`gaussian_elimination_test.mi`](gaussian_elimination_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
