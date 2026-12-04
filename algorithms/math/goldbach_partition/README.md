# Goldbach partition in Miri

Write `goldbach_partition(n)`, which returns two primes `(p, q)` with
`p + q == n` and `p <= q` for an even integer `n` greater than 2, as
Goldbach's conjecture says exists; such a pair is called a Goldbach
partition of `n`.

- Of all the partitions, return the one with the smallest `p`:
  `goldbach_partition(28)` is `(5, 23)`, not `(11, 17)`.
- Return `None` when `n` is odd or less than 4.
- Every even 64-bit signed integer must be answered, the largest included:
  deciding whether `n - p` is prime must be fast and exact there, so use a
  deterministic primality test, and form products without overflow.
- The conjecture has been checked up to 4 * 10^18; above that, `None` for an
  even `n` would be a counterexample.

---

Solution: [`goldbach_partition.mi`](goldbach_partition.mi) · Tests: [`goldbach_partition_test.mi`](goldbach_partition_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
