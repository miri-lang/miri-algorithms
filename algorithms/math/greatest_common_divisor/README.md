# Greatest common divisor in Miri

Write two functions over integers, using Euclid's algorithm:

- `gcd(a, b)` returns the largest integer that divides both `a` and `b`. The
  result is never negative, whatever the signs of the arguments;
  `gcd(a, 0)` is `|a|` and `gcd(0, 0)` is 0.
- `lcm(a, b)` returns the smallest non-negative integer that both `a` and `b`
  divide; it is 0 when either argument is 0. Compute it so that the
  intermediate value stays as small as possible.

---

Solution: [`greatest_common_divisor.mi`](greatest_common_divisor.mi) · Tests: [`greatest_common_divisor_test.mi`](greatest_common_divisor_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
