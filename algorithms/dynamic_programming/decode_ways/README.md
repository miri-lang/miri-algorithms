# Decode ways in Miri

A message of capital letters is encoded by writing A as 1, B as 2, and so on
up to Z as 26, with the codes run together: "AB" and "L" both become "12".
Write `decode_ways(digits)`, which returns how many messages a string of
digits could have come from.

- Each code is a number from 1 to 26 written without a leading zero, so `"0"`
  and `"06"` have no reading, `"10"` has one and `"30"` has none.
- Only the ASCII digits 0 to 9 are digits; a text holding anything else
  (letters, spaces, digits of other scripts such as `"١٢"`) has no reading.
- The empty text has exactly one reading, the empty message.
- The count is largest for a run of ones, where it is a Fibonacci number;
  every text of at most 91 digits has a count that fits in an `int`.
- Use dynamic programming in O(n) time, and keep only as much of the table as
  the recurrence reads: two running counts, O(1) space.

---

Solution: [`decode_ways.mi`](decode_ways.mi) · Tests: [`decode_ways_test.mi`](decode_ways_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
