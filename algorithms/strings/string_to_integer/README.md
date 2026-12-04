# String to integer in Miri

Write `string_to_integer(text)`, which reads a decimal integer from text, also
called parsing an integer or atoi. It returns the number as an `int`, or
`None` when the text does not spell one.

The accepted form, and nothing else:

- any number of ASCII whitespace characters: space, tab, line feed, carriage
  return;
- an optional sign, `+` or `-`;
- one or more ASCII digits `0` to `9`, leading zeros allowed;
- any number of ASCII whitespace characters again.

Whitespace may not stand between the sign and the digits or between two
digits. A digit from another script (an Arabic-Indic or a full-width digit)
is not a digit, and a no-break space is not whitespace: either makes the text
invalid.

Every int is read, from the smallest, `-9223372036854775808`, to the
largest, `9223372036854775807`. A number outside that range is `None`, and
the function must find that out without overflowing itself. It reads each
character once: O(n) time for n characters, and constant extra space.

---

Solution: [`string_to_integer.mi`](string_to_integer.mi) · Tests: [`string_to_integer_test.mi`](string_to_integer_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
