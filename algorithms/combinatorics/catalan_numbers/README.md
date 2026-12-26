# Catalan numbers in Miri

Write `catalan_by_recurrence(n)` and `catalan_by_binomial(n)`, which return
the `n`-th Catalan number C(n), also called the Catalan sequence (OEIS A000108):
1, 1, 2, 5, 14, 42, 132, 429, and so on. C(n) is the number of strings of `n`
pairs of balanced parentheses, and it counts many other shapes, such as the
binary trees with `n + 1` leaves. Both must return the same value wherever
both answer.

- Recurrence: C(0) = 1, and C(m) is the sum of C(i) · C(m − 1 − i) over
  `i` from 0 to `m − 1`.
- Binomial formula: C(n) = C(2n, n) / (n + 1).
- Both return the value as an optional `int`: `None` when C(n) does not fit in
  an `int`. The largest index that fits is 35, and 36 is refused. Check each
  value before it is stored, so that nothing overflows on the way.
- `n` must not be negative; a negative `n` stops the program.
- `catalan_modulo_prime(n, prime)` returns C(n) modulo a prime, for indices
  past the int range. It needs `prime` to exceed `n + 1`, and the program stops
  otherwise, since a divisor would then have no inverse modulo the prime.

The recurrence takes O(n²) time; the binomial formula O(n); a single value
modulo a prime O(n log p).

---

Solution: [`catalan_numbers.mi`](catalan_numbers.mi) · Tests: [`catalan_numbers_test.mi`](catalan_numbers_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
