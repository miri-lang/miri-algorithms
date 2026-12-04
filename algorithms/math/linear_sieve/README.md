# Linear sieve in Miri

Write a class `LinearSieve` that runs the linear sieve, also called the sieve
of Euler, over the numbers from 0 to a limit, and keeps the smallest prime
factor of each of them.

- `LinearSieve(limit)` sieves the numbers up to `limit`, crossing out each
  composite exactly once, by its smallest prime factor, so the work is O(n).
  A limit below 2 holds no primes.
- `primes()` returns every prime up to the limit, ascending.
- `smallest_prime_factor(n)` returns the smallest prime factor of `n`, or
  `None` when `n` is below 2 or above the limit.
- `factorize(n)` returns the prime factors of `n`, for `n` from 1 to the
  limit, ascending and repeated by multiplicity, in O(log n) steps by
  following smallest prime factors. One has no prime factors.
- No product formed while sieving may exceed the limit, so the only bound on
  the limit is the memory for its table.

---

Solution: [`linear_sieve.mi`](linear_sieve.mi) · Tests: [`linear_sieve_test.mi`](linear_sieve_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
