# Polynomial rolling hash in Miri

Write a polynomial hash of a sequence of integers, and a rolling version that
hashes every window of a fixed length in one pass. It is the hash behind the
Rabin–Karp string search and many duplicate-detection tools. It is also called
a rolling hash or a Rabin fingerprint.

- `polynomial_hash(values)` hashes a list of values as a polynomial in the base
  `131`, modulo the prime `1000000007`. Each value is multiplied by the base to
  the power of its distance from the end of the list, and the sum is taken
  modulo the prime. The hash of no values is `0`. Values must be non-negative;
  a value of the modulus or more hashes as its remainder.
- `rolling_hashes(values, window)` returns the hash of every run of `window`
  consecutive values, in order of the run's first position. It must run in time
  linear in the length of `values`: when the window slides one place, take out
  the value that leaves, multiply by the base, and add the value that arrives.
- A window longer than `values` gives an empty list. A window below `1` is a
  caller error.

Two equal windows always have equal hashes. Different windows can collide, so
a matching hash is a candidate to check, not a proof of equality.

The base and modulus are fixed so that every product of two residues stays
inside a 64-bit integer. Reference values: `polynomial_hash` of the code points
of `"ab"` is `12805` and of `"abc"` is `1677554`.

---

Solution: [`polynomial_rolling_hash.mi`](polynomial_rolling_hash.mi) · Tests: [`polynomial_rolling_hash_test.mi`](polynomial_rolling_hash_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
