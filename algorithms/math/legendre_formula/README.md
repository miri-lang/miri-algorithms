# Legendre's formula in Miri

Legendre's formula, also called de Polignac's formula, gives the exponent of
a prime p in n!: the sum of floor(n / p^k) for k = 1, 2, 3, ... Write two
functions:

- `prime_exponent_in_factorial(n, prime)` returns the largest k such that
  `prime`^k divides `n`!. `n` must be at least 0 and `prime` a prime number;
  the exponent in 0! = 1 is zero.
- `trailing_zeros_of_factorial(n)` returns the number of zeros at the end of
  `n`! written in base 10, the classic "factorial trailing zeros" question.

Both must be correct for every `n` up to the largest `int`, 2^63 - 1, without
ever forming a power of the prime that could overflow, and take
O(log n / log p) divisions and constant space.

---

Solution: [`legendre_formula.mi`](legendre_formula.mi) · Tests: [`legendre_formula_test.mi`](legendre_formula_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
