# Prime factorization in Miri

Write `prime_factors(n)`, which returns the prime factors of a positive
integer `n` by trial division, also called integer factorization by trial
division.

- The factors come in ascending order, each repeated as often as it
  divides `n`, so their product is `n`: `prime_factors(360)` is
  `[2, 2, 2, 3, 3, 5]`.
- One has no prime factors; a prime is its own only factor.
- `n` must be at least 1. Every positive 64-bit signed integer, the largest
  included, must be factored without overflow.
- It makes O(sqrt(n)) divisions in the worst case.

---

Solution: [`prime_factorization.mi`](prime_factorization.mi) · Tests: [`prime_factorization_test.mi`](prime_factorization_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
