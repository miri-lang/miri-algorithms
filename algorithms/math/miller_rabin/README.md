# Miller–Rabin primality test in Miri

Write `is_prime(n)` for a 64-bit unsigned integer `n`, using the
Miller–Rabin test, also called the Rabin–Miller strong probable prime test,
in its deterministic form: with a fixed set of bases chosen so that no
64-bit composite passes all of them, the answer is certain, not probable.

- Every value of `u64` must be answered correctly, from 0 to
  2^64 - 1; 0 and 1 are not prime.
- The bases are the first twelve primes, 2 to 37, which together have no
  common strong pseudoprime below 3.3 * 10^24.
- A product of two residues modulo n can need 128 bits; it must not
  overflow.
- It makes O(log n) modular multiplications per base and uses constant
  space.

---

Solution: [`miller_rabin.mi`](miller_rabin.mi) · Tests: [`miller_rabin_test.mi`](miller_rabin_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
