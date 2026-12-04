# Totient sieve in Miri

Write `totients_up_to(limit)`, which returns Euler's totient phi(k) for every
k from 0 to `limit` at once, as a list whose entry at index k is phi(k): the
number of integers from 1 to k that share no factor with k. It is also called
a phi sieve.

- Entry 0 is 0 and entry 1 is 1; a negative limit gives an empty list.
- Use a sieve rather than factorising each number: start every entry at its
  own index, and for each prime p met on the way up, multiply every multiple
  of p by (1 - 1/p).
- The running time is O(n log log n) and the table takes O(n) space. No entry
  exceeds its index, so the limit is bounded by memory, not by overflow.

---

Solution: [`totient_sieve.mi`](totient_sieve.mi) · Tests: [`totient_sieve_test.mi`](totient_sieve_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
