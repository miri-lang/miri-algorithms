# Linear Diophantine equation in Miri

Write `linear_diophantine(a, b, c)`, which solves the linear Diophantine
equation `a * x + b * y = c` in integers, also called Bézout's equation. It
returns one solution as a `Solution` holding `x` and `y`, or `None` when the
equation has no integer solution, which happens exactly when the greatest
common divisor of `a` and `b` does not divide `c`.

- When `b` is not zero, return the solution with the smallest non-negative
  `x`; every solution differs from it by a multiple of `b / gcd(a, b)` in `x`.
- When `b` is zero and `a` is not, the solution has `x = c / a` and `y` = 0.
- When `a` and `b` are both zero, only `c` = 0 is solvable, by `x` = `y` = 0.
- Every argument lies between -(2^62 - 1) and 2^62 - 1, and no intermediate
  value may overflow within that range.

The cost is O(log min(|a|, |b|)) divisions and constant extra space.

---

Solution: [`linear_diophantine.mi`](linear_diophantine.mi) · Tests: [`linear_diophantine_test.mi`](linear_diophantine_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
