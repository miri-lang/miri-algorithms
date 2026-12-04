# Modular exponentiation in Miri

Write `modular_exponentiation(base, exponent, modulus)`, also called modular
power or power mod. It returns `base` raised to the power `exponent`, modulo
`modulus`, as a number from 0 up to, not including, `modulus`.

- `exponent` is zero or more and `modulus` is at least 1.
- A negative base is reduced to its non-negative remainder first.
- Zero to the power zero is 1, so an exponent of 0 gives `1 % modulus`: 1,
  or 0 when the modulus is 1.
- Every modulus up to the largest `int` must work: the intermediate products
  may not overflow.

Use repeated squaring, so that the cost is O(log exponent) multiplications
and constant extra space.

---

Solution: [`modular_exponentiation.mi`](modular_exponentiation.mi) · Tests: [`modular_exponentiation_test.mi`](modular_exponentiation_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
