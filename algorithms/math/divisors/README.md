# Divisors of a number in Miri

Write three functions over a positive integer `n`, computing its divisors,
the number of divisors d(n) and the sum of divisors sigma(n), also called the
divisor function:

- `divisors(n)` returns every positive divisor of `n`, 1 and `n` included, in
  ascending order.
- `divisor_count(n)` returns how many there are.
- `divisor_sum(n)` returns their sum, or `None` when the sum is larger than
  the largest `int` (as it is for 2^63 - 1).

`n` must be at least 1. All three must be correct for every `n` up to the
largest `int`, 2^63 - 1, with no intermediate value overflowing. Work from
the prime factorisation of `n`, found by trial division up to the square root
of what is left of `n`, so the cost is O(sqrt(n)) divisions in the worst
case, plus ordering the list.

---

Solution: [`divisors.mi`](divisors.mi) · Tests: [`divisors_test.mi`](divisors_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
