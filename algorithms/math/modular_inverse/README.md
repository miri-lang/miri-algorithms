# Modular inverse in Miri

Write `modular_inverse(value, modulus)`, the modular multiplicative inverse.
It returns the number `x` from 0 up to, not including, `modulus` for which
`value * x` leaves remainder 1 when divided by `modulus`, or `None` when
there is no such number, which happens exactly when `value` and `modulus`
share a factor greater than 1.

- `modulus` is at least 1, and every modulus up to the largest `int` must
  work without overflow.
- A negative `value` stands for its non-negative remainder modulo `modulus`;
  a value larger than the modulus is reduced the same way.
- Zero has no inverse, except modulo 1, where every number, the inverse
  included, is 0.

Use the extended Euclidean algorithm: O(log modulus) divisions and constant
extra space.

---

Solution: [`modular_inverse.mi`](modular_inverse.mi) · Tests: [`modular_inverse_test.mi`](modular_inverse_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
