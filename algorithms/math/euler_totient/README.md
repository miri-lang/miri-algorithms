# Euler's totient function in Miri

Write `euler_totient(n)`, Euler's totient function phi(n), also called Euler's
phi function: the number of integers from 1 to `n` that share no factor with
`n` other than 1.

- `n` must be at least 1, and `euler_totient(1)` is 1.
- The function must be correct for every `n` up to the largest `int`,
  2^63 - 1, with no intermediate value overflowing.
- Work from the prime factorisation of `n`: phi(n) is `n` multiplied by
  (1 - 1/p) for each distinct prime `p` dividing it. Find the primes by trial
  division, dividing each one out as it is found, so that the search ends at
  the square root of what is left of `n`. That is O(sqrt(n)) divisions in the
  worst case, with constant extra space.

---

Solution: [`euler_totient.mi`](euler_totient.mi) · Tests: [`euler_totient_test.mi`](euler_totient_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
