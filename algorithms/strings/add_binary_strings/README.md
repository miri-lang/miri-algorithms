# Add binary strings in Miri

Write `add_binary_strings(first, second)`, which adds two non-negative
numbers written in binary, also called binary addition of strings. The
operands may be of any length, far longer than an `int`, so the sum must be
formed digit by digit, never by converting to a number.

The result is the sum written in binary without leading zeros, or `"0"` for
zero. Leading zeros in the operands are allowed. The function returns `None`
when either operand is empty or holds any character other than the ASCII
digits `0` and `1`: a sign, a space, a letter, or a digit from another script
such as an Arabic-Indic or a full-width one.

For operands of m and n digits it takes O(m + n) time and O(m + n) space.

---

Solution: [`add_binary_strings.mi`](add_binary_strings.mi) · Tests: [`add_binary_strings_test.mi`](add_binary_strings_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
