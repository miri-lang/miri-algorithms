# Binomial coefficients modulo a prime in Miri

Write a table that answers C(n, k) modulo a prime `p`: the number of ways to
choose `k` things out of `n`, reduced modulo `p`. Also called "n choose k",
the binomial coefficient, it is what counting problems usually need when the
exact value would overflow. Build the table once, with the factorials and the
inverse factorials of every number up to a bound, so that each later query
costs constant time. Do not compute the coefficient from Pascal's triangle
for each query.

- `BinomialTable(prime, bound)` builds the table. `prime` is a prime number,
  and `bound` must be below it, since a factorial that the prime divides has
  no inverse. The table stops the program when `bound` is not below `prime`.
- `choose(n, k)` returns C(n, k) modulo `prime`, for `n` up to the bound. It
  is 0 when `k` is negative or greater than `n`, and it stops the program when
  `n` is above the bound.
- Inverses come from Fermat's little theorem: the inverse of a number `a`
  modulo `p` is `a` raised to the power `p - 2`, computed by fast
  exponentiation.
- Products must not overflow, so every prime an `int` can hold must work.

Building the table takes O(bound + log p) time and O(bound) space; each query
takes O(1) time.

---

Solution: [`binomial_modulo_prime.mi`](binomial_modulo_prime.mi) · Tests: [`binomial_modulo_prime_test.mi`](binomial_modulo_prime_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
