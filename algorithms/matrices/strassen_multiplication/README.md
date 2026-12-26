# Strassen matrix multiplication in Miri

Strassen's algorithm multiplies two square matrices faster than the ordinary
definition does. Also called Strassen's method or fast matrix multiplication.
The ordinary product of two matrices split into four half-size blocks needs
eight block products. Strassen found sums and differences of the blocks from
which the four blocks of the product follow with only seven products, and since
each half-size product is split the same way, the saving compounds.

Write `multiply(left, right)` for the Miri programming language, a statically
typed, natively compiled programming language with first-class GPU programming.
Both arguments are square matrices of integers, written as lists of rows, and
they must have the same size. The function returns `Result.Ok` holding their
product in the same form.

A matrix whose size is not a power of two cannot be split evenly, so it is
padded with zero rows and columns up to the next power of two, multiplied, and
the product is cropped back to the original size. At a block size of eight or
less the recursion stops and the ordinary product is used, because the extra
additions of the seven-product scheme cost more than they save on small blocks.

When either matrix is not square, or the two sizes differ, the function returns
`Result.Err` with the message `"strassen multiplication needs two square matrices of the same size"`.
A ragged matrix is not square and gets the same error. The empty matrix
multiplies to the empty matrix. Neither argument is changed.

The method runs in O(n^2.81) time for an `n` by `n` matrix, the exponent being
log base 2 of 7, and uses O(n^2) space.

---

Solution: [`strassen_multiplication.mi`](strassen_multiplication.mi) · Tests: [`strassen_multiplication_test.mi`](strassen_multiplication_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
