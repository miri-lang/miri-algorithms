# Base conversion in Miri

Write two functions that convert between integers and their text in any base
from 2 to 36, also called radix conversion: binary, octal, decimal,
hexadecimal and the rest. The digits past 9 are the letters `a` to `z`.

- `to_base(n, base)` returns `n` written in `base`, with lowercase letters and
  a leading `-` when `n` is negative. Zero is written `0`, and there are no
  leading zeros otherwise.
- `from_base(text, base)` returns the integer that `text` writes in `base`, or
  `None` when it is not one: when the text is empty or only a sign, holds a
  character that is not a digit of the base, or writes a number outside the
  range of `int`. Letters may be in either case, leading zeros are allowed,
  and a single leading `-` makes the number negative; no other sign or space
  is accepted.

A base outside 2 to 36 is a mistake of the caller and stops the program. Both
functions are correct for every integer, the most negative included, whose
absolute value does not fit in an `int`; reading must detect a number that is
too large without overflowing on the way. Each takes time proportional to the
number of digits.

---

Solution: [`base_conversion.mi`](base_conversion.mi) · Tests: [`base_conversion_test.mi`](base_conversion_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
