# Horner's method in Miri

Horner's method, also called Horner's rule, evaluates a polynomial at a point
with one multiplication and one addition per coefficient. It is the usual way
to evaluate a polynomial, and the same pass can return the derivative.

A polynomial is given as a list of its coefficients from the constant term
upwards: `[c0, c1, ..., cn]` stands for `c0 + c1 x + ... + cn x^n`. The empty
list is the zero polynomial.

Write two functions that evaluate a polynomial at `x`, one for `int`
coefficients and one for `float` coefficients:

- `horner_int(coefficients, x)` returns the value as an `int`. It is exact
  while every partial value fits in an `int`. A partial value is at most the sum
  of the absolute values of the coefficients, each times `max(1, |x|)` to the
  power of its position, so when that sum is at most `10^18` nothing overflows.
  Past that bound an overflow stops the program.
- `horner_float(coefficients, x)` returns the value as a `float`, correct up to
  floating-point rounding.

Write `horner_with_derivative(coefficients, x)` for `float` coefficients. It
returns a pair `(value, derivative)`: the value of the polynomial at `x` and its
slope there, computed in one pass.

The arguments are not changed. Each function runs in time linear in the number
of coefficients, and uses constant extra space.

---

Solution: [`horner_evaluation.mi`](horner_evaluation.mi) · Tests: [`horner_evaluation_test.mi`](horner_evaluation_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
