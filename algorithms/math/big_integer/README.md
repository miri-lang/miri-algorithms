# Big integers in Miri

Write a number type for whole numbers of any size, also called arbitrary-precision
integers or bignums, for a programming language whose `int` holds only 64 bits. A
value keeps its digits, so sums and products never overflow; the only limit is the
memory the digits take.

Provide `BigInteger`, a class holding a sign and the decimal digits of the magnitude,
least significant digit first (base 10, one digit per list element), and these
operations:

- `parse_big_integer(text)` reads a number from decimal text: an optional `+` or
  `-`, then one or more digits. Leading zeros are allowed and dropped, so `"007"` is
  7 and `"-0"` is zero. Any other text, including the empty text, returns an error
  that names the text. It returns `Result`, not a sentinel.
- `to_text()` gives the decimal text, with a leading `-` when negative. Zero is `"0"`.
- `+` adds two numbers. It is the `Addable` operator, so it is written as `a + b`.
- `subtract(other)`, `negate()` and `multiply(other)` return new numbers. Multiplication
  is schoolbook: every digit against every digit.
- `compare(other)` returns -1, 0 or 1. It is the `Comparable` operator, so `<`, `<=`,
  `>` and `>=` follow it, and `equals(other)` is the `Equatable` operator `==`.

Every value has one representation: zero is never negative and has no high zeros, so
two equal numbers hold the same digits. An operation never changes its operands.

The cost is linear in the number of digits for addition, subtraction and comparison,
and proportional to the product of the two digit counts for multiplication.

---

Solution: [`big_integer.mi`](big_integer.mi) · Tests: [`big_integer_test.mi`](big_integer_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
