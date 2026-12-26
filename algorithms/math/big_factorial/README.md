# Big factorial in Miri

Write `factorial_text(n)`, which returns n! (n factorial, the product of the whole
numbers from 1 to n) written out exactly in decimal, as text. Zero factorial and one
factorial are both `"1"`.

An `int` holds factorials only up to 20!, so the product must be kept in digits:
multiply the digits by each factor in turn, carrying as you go. The answer must be
exact for any n the program is given, so 100! (158 digits) and 1000! (2568 digits)
are both correct.

- `n` must not be negative; a negative `n` stops the program.
- The text has no sign and no leading zeros.

The cost is O(n * d) digit operations, where d is the number of digits of n!.

---

Solution: [`big_factorial.mi`](big_factorial.mi) · Tests: [`big_factorial_test.mi`](big_factorial_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
