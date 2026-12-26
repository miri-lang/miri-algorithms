# Modular square root in Miri

Write `modular_square_roots(value, prime)`, which finds the square roots of
`value` modulo an odd prime, by the Tonelli-Shanks algorithm (Tonelli, 1891;
Shanks, 1973). A root `r` satisfies `r * r` leaving the same remainder as
`value` when divided by `prime`. The function returns both roots as a pair
`(smaller, larger)`, or `None` when `value` has no root.

- The pair is `(0, 0)` when `value` is a multiple of `prime`: zero has the
  single root 0.
- A nonzero value that has a root has exactly two, `r` and `prime - r`.
- A value with no root is a non-residue; `None` is returned for it. Whether a
  value has a root is decided by Euler's criterion, `value^((prime - 1) / 2)`.
- Any `int` is accepted as a value; a negative one stands for its non-negative
  remainder.
- The prime must be an odd prime, at least 3; any other modulus stops the
  program. Primality is not checked, so the caller supplies a prime.
- Every odd prime an `int` can hold must work: products of residues must not
  overflow.

The cost required is O(log^2 prime) modular multiplications at most, and a
prime that is 3 modulo 4 needs one modular power.

---

Solution: [`tonelli_shanks.mi`](tonelli_shanks.mi) · Tests: [`tonelli_shanks_test.mi`](tonelli_shanks_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
