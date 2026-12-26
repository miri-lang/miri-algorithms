# Discrete logarithm in Miri

Write `discrete_logarithm(base, target, modulus)`, also called the discrete log
problem. It returns the least `x >= 0` for which `base^x` leaves the same
remainder as `target` when divided by `modulus`, and `None` when no such `x`
exists. It is the inverse of modular exponentiation. No method much faster than
a square root of the modulus is known for it in general.

- `modulus` is at least 2. The result is found by baby-step giant-step, due to
  Daniel Shanks (1971), so the cost is O(sqrt(modulus)) table operations.
- `base` must share no factor with `modulus`, so that its inverse exists. A
  base that does share a factor stops the program.
- `target` may be any `int`: a negative one stands for its non-negative
  remainder. A target that shares a factor with the modulus has no logarithm,
  since a power of an invertible base is always invertible.
- The result is `None` when `target` is not a power of `base` modulo `modulus`.
  Every base has 1 as its power with exponent 0, so `target` 1 gives 0.
- The practical limit is a modulus up to 10^12, where the table has about
  10^6 entries.

The answer is an exponent, so the result is an `int?`. The same method works
for any modulus whose base is invertible. A prime modulus is the usual case.

---

Solution: [`discrete_logarithm.mi`](discrete_logarithm.mi) · Tests: [`discrete_logarithm_test.mi`](discrete_logarithm_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
