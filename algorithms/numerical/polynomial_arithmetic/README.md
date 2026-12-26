# Polynomial arithmetic in Miri

Polynomial arithmetic is the addition, subtraction, multiplication and division
with remainder of polynomials, the rules taught in school algebra applied to
coefficient lists. It is the base of polynomial division and of the root-finding
and interpolation methods built on it.

A polynomial is a list of its coefficients from the constant term upwards:
`[c0, c1, ..., cn]` stands for `c0 + c1 x + ... + cn x^n`. The coefficients are
`int`s. The zero polynomial is the empty list, and every result is written with
its trailing zeros (its high-degree zeros) removed, so that two equal
polynomials have equal lists.

Write these functions:

- `normalised(coefficients)` returns the list with the high-degree zeros removed.
- `degree(coefficients)` returns the degree as an `int?`, which is `None` for the
  zero polynomial.
- `add(first, second)`, `subtract(first, second)` and `multiply(first, second)`
  return the sum, the difference and the product.
- `divide(dividend, divisor)` returns a `Result<Division, String>`. A `Division`
  has two fields, `quotient` and `remainder`, with
  `dividend = quotient * divisor + remainder` and the remainder of lower degree
  than the divisor. Dividing by the zero polynomial is an `Err`. So is a divisor
  whose leading coefficient is not `1` or `-1`: with integer coefficients the
  quotient of such a divisor need not have integer coefficients, so the division
  is refused rather than rounded.
- `evaluate(coefficients, x)` returns the value at an integer point. It is exact
  while every partial value fits in an `int`, which holds when the sum of the
  absolute coefficients times `max(1, |x|)` to their powers is at most `10^18`.

Dividing a polynomial of lower degree than the divisor gives the empty quotient
and the dividend itself as the remainder. The arguments are not changed.

---

Solution: [`polynomial_arithmetic.mi`](polynomial_arithmetic.mi) · Tests: [`polynomial_arithmetic_test.mi`](polynomial_arithmetic_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
