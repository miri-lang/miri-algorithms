# Binomial coefficient in Miri

Write `binomial_coefficient(n, k)`, which returns C(n, k), also written
"n choose k": the number of ways to choose `k` things out of `n` distinct
things, without regard to order. Use the multiplicative formula
C(n, i + 1) = C(n, i) · (n − i) / (i + 1), not factorials or Pascal's
triangle.

- `n` must not be negative. When `k` is negative or greater than `n` there
  is no way to choose, and the answer is 0.
- The answer is optional: it is `None` when C(n, k) does not fit in an
  `int`. No intermediate value may overflow on the way to an answer that
  fits, so C(66, 33) = 7219428434016265740 and C(2³², 2) must both be
  answered, and C(67, 33) must be `None`.

The cost is O(min(k, n − k)) multiplications and constant extra space.

---

Solution: [`binomial_coefficient.mi`](binomial_coefficient.mi) · Tests: [`binomial_coefficient_test.mi`](binomial_coefficient_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
