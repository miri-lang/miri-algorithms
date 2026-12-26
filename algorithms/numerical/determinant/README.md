# Determinant in Miri

The determinant of a square matrix is a single number that says how the
matrix scales volume: it is zero exactly when the matrix is singular, so its
rows, or columns, are dependent, and the sign tells whether it reverses
orientation. It is defined by cofactor expansion, which takes a factorial
number of steps, so the practical method is elimination: clear each column
below the diagonal, then multiply the diagonal and flip the sign for each row
swap.

Write two functions for the Miri programming language, a statically typed,
natively compiled programming language with first-class GPU programming.

`determinant(matrix)` takes a square matrix of floats as a list of rows and
returns its determinant as a float. Use elimination with partial pivoting: at
each column, swap in the row with the largest entry at or below the diagonal.
A column with no nonzero entry at or below the diagonal makes the matrix
singular, and the result is zero. Floats cannot be exact, so a singular matrix
may also come out as a tiny nonzero number through rounding.

`bareiss_determinant(matrix)` takes a square matrix of integers and returns its
determinant exactly as an integer, by the Bareiss algorithm. Each step divides
the new entries by the pivot of the step before, and every division is exact,
so the intermediate values are integers and no fractions appear. A zero pivot is
cured by swapping in a lower row with a nonzero entry in that column, which
flips the sign. A column of zeros makes the determinant zero. An overflow of
`int` in the middle of a step stops the program, as does a matrix that is not
square.

The determinant of an empty matrix is one, and of a 1 by 1 matrix is its only
entry. Neither function changes the matrix it is given.

Both run in O(n³) time for an `n` by `n` matrix, and use O(n²) space for the
working copy.

---

Solution: [`determinant.mi`](determinant.mi) · Tests: [`determinant_test.mi`](determinant_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
