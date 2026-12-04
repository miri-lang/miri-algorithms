# Integer power in Miri

Write `integer_power(base, exponent)` by exponentiation by squaring, also
called binary exponentiation or fast power. It returns `base` raised to the
power `exponent` as `Some(power)`, or `None` when the power does not fit in an
`int`.

- Every `int` base is accepted, negative ones included, and every exponent
  from 0 up; zero to the power zero is 1.
- The full range of `int` is usable: `(-2)^63`, the smallest `int`, is
  returned, while `2^63` is `None`.
- Overflow must be detected without stopping the program, including for
  huge exponents on a base of 0, 1 or -1, which always fit.

The cost is O(log exponent) multiplications and constant extra space.

---

Solution: [`integer_power.mi`](integer_power.mi) · Tests: [`integer_power_test.mi`](integer_power_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
