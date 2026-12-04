# Trial division primality test in Miri

Write `is_prime(n)`, which returns whether the integer `n` is prime, by trial
division: trying divisors up to the square root of `n`. It is the simplest
primality test, also called the naive primality test.

- A prime is greater than 1 and divisible only by 1 and itself, so 0, 1 and
  every negative number are not prime.
- It must be correct for every 64-bit signed integer, the largest included:
  the bound on the divisors must be checked without squaring a divisor,
  which could overflow.
- After 2 and 3, only candidates of the form 6k - 1 and 6k + 1 need to be
  tried.
- It makes O(sqrt(n)) divisions in the worst case and uses constant space.

---

Solution: [`trial_division_primality.mi`](trial_division_primality.mi) · Tests: [`trial_division_primality_test.mi`](trial_division_primality_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
