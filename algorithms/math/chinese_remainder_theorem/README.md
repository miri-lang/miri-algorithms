# Chinese remainder theorem in Miri

Write `chinese_remainder(congruences)`, which solves a system of
simultaneous congruences by the Chinese remainder theorem. A `Congruence`
holds a `remainder` and a `modulus` and stands for the condition that a
number leaves `remainder` when divided by `modulus`.

The function returns the single congruence that the numbers satisfying every
condition satisfy: its modulus is the least common multiple of all the
moduli, and its remainder lies from 0 up to, not including, that modulus. It
returns `None` when no number satisfies them all.

- The moduli need not be pairwise coprime: `x = 3 (mod 4)` and `x = 5 (mod 6)`
  combine to `x = 11 (mod 12)`, while `x = 1 (mod 4)` and `x = 2 (mod 6)` have
  no solution.
- Every modulus is at least 1, and their least common multiple must fit in an
  `int`. No intermediate value may overflow within that range.
- A remainder may be any `int`; a negative one, or one larger than its
  modulus, stands for its non-negative remainder.
- An empty system is satisfied by every integer: the answer is 0 modulo 1.

For k congruences whose moduli have least common multiple M, the cost is
O(k log M), with constant extra space.

---

Solution: [`chinese_remainder_theorem.mi`](chinese_remainder_theorem.mi) · Tests: [`chinese_remainder_theorem_test.mi`](chinese_remainder_theorem_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
