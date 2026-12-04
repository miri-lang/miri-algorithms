# Segmented sieve of Eratosthenes in Miri

Write `primes_between(low, high)`, which returns every prime p with
`low <= p <= high`, in ascending order, using a segmented sieve of
Eratosthenes, also called a windowed or range sieve.

- First find the base primes up to sqrt(high) with a plain sieve, then
  sieve the window one segment of about sqrt(high) numbers at a time,
  crossing out the multiples of the base primes.
- The window may start below 2, and may be empty (`low > high`); only the
  primes it holds are returned.
- Memory must grow with sqrt(high) and the segment, not with high, and no
  arithmetic step may overflow, whatever the window: the only limit on high
  is that the base primes fit in memory.
- The running time is O((high - low + sqrt(high)) log log high).

---

Solution: [`segmented_sieve.mi`](segmented_sieve.mi) · Tests: [`segmented_sieve_test.mi`](segmented_sieve_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
