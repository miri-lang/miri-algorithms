# Rational numbers in Miri

Write a rational number type, also called a fraction type: an exact fraction
`numerator / denominator` of two whole numbers, with addition, subtraction,
multiplication, division, comparison and text output. Floating-point numbers cannot
hold 1/3 exactly; a fraction can.

Provide `Rational`, a class with two `int` parts, and these operations:

- `rational(numerator, denominator)` builds a fraction. It returns an error when the
  denominator is zero. The fraction is kept in lowest terms with a positive
  denominator, so `6/-8` is `-3/4` and zero is `0/1`.
- `+` adds two fractions, through the `Addable` trait. The sum is in lowest terms.
- `subtract(other)` and `multiply(other)` return the difference and the product.
- `divide(other)` returns the quotient as a result. It is an error when `other` is zero.
- `compare(other)` returns -1, 0 or 1 through the `Comparable` trait, so `<`, `<=`,
  `>` and `>=` follow it. `==` is equality, through the `Equatable` trait; two
  fractions are equal exactly when their parts are.
- `to_text()` writes the fraction as `"numerator/denominator"`, always with the
  denominator, so `3/4`, `-3/4` and `2/1`.

Each numerator and denominator is an `int`. A result that does not fit in an `int`
stops the program, and so does a numerator equal to the smallest `int`, since its
negation does not fit. Addition and multiplication cancel common factors before
they multiply, which keeps the intermediate products small: a sum such as
1/4294967296 + 1/4294967296 is computed without forming the unreduced denominator
2^64. Comparison forms its cross products in 128 bits, so it never
overflows.

Operations never change their operands.

---

Solution: [`rational_numbers.mi`](rational_numbers.mi) · Tests: [`rational_numbers_test.mi`](rational_numbers_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
