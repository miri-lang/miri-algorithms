# Matrix exponentiation in Miri

Use matrix exponentiation, also called the matrix power method, to find a far
term of a linear recurrence without computing every term before it. Write two
functions.

- `matrix_power(matrix, exponent, modulus)` returns the square matrix `matrix`
  raised to the power `exponent`, with every entry reduced modulo `modulus`.
  The exponent 0 gives the identity matrix. Negative entries are reduced to
  their remainders first, and the argument is not changed.
- `recurrence_term(coefficients, initial, index, modulus)` returns the term
  a(index) of the recurrence a(n) = c1 * a(n - 1) + ... + ck * a(n - k), where
  `coefficients` holds c1 to ck and `initial` holds a(0) to a(k - 1). It is
  reduced modulo `modulus`, so the result lies from 0 up to, not including,
  `modulus`. For `index` below k the answer is the initial term itself. The
  tribonacci numbers, for example, are the recurrence with coefficients
  1, 1, 1 and initial terms 0, 0, 1.

Build the matrix from the recurrence, a companion matrix whose first row holds
the coefficients and whose subdiagonal holds ones, and reach the index by
repeated squaring, so that the cost is O(log index) matrix products. Products
of entries must not overflow, so every modulus an `int` can hold must work.

The lists in `recurrence_term` must not be empty and must have the same length,
and the modulus must be at least 1. A matrix that is not square, and an index
below 0, stop the program. The Pell numbers are the recurrence with coefficients
2, 1 and initial terms 0, 1: 0, 1, 2, 5, 12, 29, 70, and so on.

---

Solution: [`matrix_exponentiation.mi`](matrix_exponentiation.mi) · Tests: [`matrix_exponentiation_test.mi`](matrix_exponentiation_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
