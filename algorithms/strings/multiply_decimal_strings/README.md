# Multiply decimal strings in Miri

Write `multiply_decimal_strings(first, second)`, which multiplies two
non-negative numbers written in decimal, also called multiplying large
numbers given as strings. The operands may be of any length, far longer than
an `int`, so the product must be formed digit by digit by long
multiplication, never by converting to a number.

The result is the product written in decimal without leading zeros, or `"0"`
for zero. Leading zeros in the operands are allowed. The function returns
`None` when either operand is empty or holds any character other than the
ASCII digits `0` to `9`: a sign, a space, a letter, or a digit from another
script such as an Arabic-Indic, a Devanagari or a full-width one.

For operands of m and n digits it takes O(m * n) time and O(m + n) space.

---

Solution: [`multiply_decimal_strings.mi`](multiply_decimal_strings.mi) · Tests: [`multiply_decimal_strings_test.mi`](multiply_decimal_strings_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
