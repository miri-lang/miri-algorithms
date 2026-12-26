# Möbius function in Miri

Write `mobius_up_to(limit)`, which returns the Möbius function μ(n) for every
whole number `n` from 0 up to `limit`, computed with a linear sieve. The
Möbius function (named after August Ferdinand Möbius) is:

- 1 when `n` is 1;
- 0 when a square of a prime divides `n`, such as 4, 8, 9 or 12;
- otherwise (-1) raised to the number of distinct prime factors of `n`: -1 for
  a prime, +1 for 6 = 2 * 3, and -1 for 30 = 2 * 3 * 5.

The first terms, for n = 1, 2, 3, ..., are 1, -1, -1, 0, -1, 1, -1, 0, 0, 1
(OEIS A008683).

- The result is a list with `limit + 1` elements, and element `n` is μ(n).
  Element 0 is 0, since the function is not defined at 0.
- The limit must not be negative; a negative limit stops the program. A limit
  of 0 gives the list `[0]`.
- Each composite number is set once, from its smallest prime factor, so the cost
  is linear in the limit: O(limit) time and space.
- The sum of μ(d) over the divisors d of `n` is 1 when `n` is 1 and 0 for every
  larger `n`. The sum of μ(n) up to `n` is the Mertens function, which the
  tests check at a few known values.

---

Solution: [`mobius_sieve.mi`](mobius_sieve.mi) · Tests: [`mobius_sieve_test.mi`](mobius_sieve_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
