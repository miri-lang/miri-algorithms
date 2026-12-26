# Sum of two squares in Miri

Write three functions for sums of two squares, x² + y² with whole numbers x and
y. Fermat's theorem on sums of two squares settles which numbers are sums.

- `is_sum_of_two_squares(n)` returns whether `n` is a sum of two squares. Zero
  is 0² + 0² and one is 0² + 1². By Fermat's theorem, `n` is a sum exactly when
  every prime congruent to 3 modulo 4 divides `n` to an even power. The answer
  comes from the factorisation of `n`.
- `sum_of_two_squares(n)` returns one representation `(a, b)` with a ≤ b and
  a² + b² = n, as a pair, or `None` when there is none. Zero gives (0, 0). When
  a number has several representations, any one may be returned. For example,
  25 gives (0, 5) or (3, 4), and 49 gives only (0, 7).
- `representations(n)` returns every representation `(a, b)` with 0 ≤ a ≤ b and
  a² + b² = n, in increasing order of a: for 25 that is (0, 5) and (3, 4). It
  tries every first square up to the square root of n / 2, so it is meant for
  small numbers.

A negative argument stops the program. The factorisation costs O(sqrt(n))
trial divisions in the worst case, so it is comfortable up to about 10^12.
Products in the representation must not overflow, so the components are
computed in a wider integer. The cost of `sum_of_two_squares` is that
factorisation, plus a square root of -1 modulo each prime congruent to 1 modulo
4, found in O(log² p) operations.

The representation of a prime p congruent to 1 modulo 4 comes from a square root
of -1 modulo p. The method is that of Hermite and Serret, the Euclidean
algorithm stopped early. The representation of a larger number then comes from
multiplying the Gaussian integers of its prime factors, whose norms multiply.

---

Solution: [`sum_of_two_squares.mi`](sum_of_two_squares.mi) · Tests: [`sum_of_two_squares_test.mi`](sum_of_two_squares_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
