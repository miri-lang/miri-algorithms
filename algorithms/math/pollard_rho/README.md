# Pollard's rho factorization in Miri

Write `pollard_rho(n)`, which finds a divisor of a composite 64-bit unsigned
integer `n` other than 1 and `n` with Pollard's rho algorithm, and
`prime_factors(n)`, which uses it to factor `n` completely. Pollard's rho is
also called the rho method or Pollard's Monte Carlo factorization.

- `pollard_rho` walks the map x -> x^2 + c modulo n with Floyd's cycle
  detection, starting at 2 with c = 1, and moves to the next c when a walk
  meets itself modulo n. It needs a composite `n`.
- `prime_factors` returns the prime factors of a positive `n` in ascending
  order, each repeated as often as it divides `n`; one has no prime factors.
  It splits `n` by Pollard's rho until every part is prime, deciding
  primality with a deterministic Miller–Rabin test.
- Every value of `u64`, up to 2^64 - 1, must be handled without overflow.
- Finding a factor takes about O(n^(1/4)) multiplications, expected.

---

Solution: [`pollard_rho.mi`](pollard_rho.mi) · Tests: [`pollard_rho_test.mi`](pollard_rho_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
