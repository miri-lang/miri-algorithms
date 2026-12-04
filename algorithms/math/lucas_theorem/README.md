# Lucas's theorem in Miri

Write `binomial_modulo_prime(n, k, prime)`, which computes the binomial
coefficient C(n, k), the number of ways to choose `k` items out of `n`,
modulo a prime, by Lucas's theorem: written in base `prime`, C(n, k) is
congruent to the product of the binomial coefficients of the corresponding
digits of `n` and `k`.

- `n` and `k` are zero or more and may be as large as an `int` allows; C(n, k)
  itself is never computed in full.
- C(n, k) is 0 when `k` exceeds `n`, and 1 when `k` is 0 or `n`.
- `prime` must be a prime number, and every prime up to the largest `int`
  must work without overflow.

Each pair of digits costs at most min(k_i, n_i - k_i) multiplications and one
modular inversion, over log_p n digits, with constant extra space.

---

Solution: [`lucas_theorem.mi`](lucas_theorem.mi) · Tests: [`lucas_theorem_test.mi`](lucas_theorem_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
