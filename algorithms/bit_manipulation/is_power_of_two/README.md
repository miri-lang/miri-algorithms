# Is power of two in Miri

Write a test for whether an integer is a power of two: 1, 2, 4, 8, and so on.

- `is_power_of_two(value)` takes an `int` and returns whether it is a power of
  two. The powers of two in an `int` run from 1 to 2^62; 2^63 does not fit.
- Zero and every negative number are not powers of two, the smallest `int`
  included.
- The test uses one bit trick: a power of two has a single set bit, so
  `value & (value - 1)` is zero exactly for the powers of two above zero.

The cost is O(1) time and O(1) space.

---

Solution: [`is_power_of_two.mi`](is_power_of_two.mi) · Tests: [`is_power_of_two_test.mi`](is_power_of_two_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
