# Extended Euclidean algorithm in Miri

Write `extended_euclid(a, b)`, the extended Euclidean algorithm, also called
the extended GCD. It returns a `Bezout` value holding the greatest common
divisor `gcd` of the two integers together with Bézout coefficients `x` and
`y`, integers for which `a * x + b * y == gcd`.

- The divisor is never negative, whatever the signs of the arguments.
- `extended_euclid(a, 0)` has the divisor `|a|`; `extended_euclid(0, 0)` has
  the divisor 0, with `x` = 1 and `y` = 0.
- It works for every pair of `int` values except those involving the smallest
  `int`, whose size has no positive counterpart, and no intermediate value may
  overflow on the way.

It makes O(log min(|a|, |b|)) divisions and uses constant extra space.

---

Solution: [`extended_euclid.mi`](extended_euclid.mi) · Tests: [`extended_euclid_test.mi`](extended_euclid_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
