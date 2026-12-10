# Remove k digits in Miri

A non-negative number is written as a string of decimal digits. Delete
exactly `k` of its digits, keeping the rest in their order, so that the
number they make is as small as possible. For `"1432219"` and `k` = 3 the
answer is `"1219"`.

Write `remove_k_digits(number, k)`, which returns that smallest number as a
string.

- The result has no leading zeros: deleting one digit of `"10200"` gives
  `"200"`. When no digit is left, or only zeros, the result is `"0"`.
- The input may have leading zeros of its own, and may be empty when `k` is 0.
- A `k` below zero or larger than the number of digits stops the program, and
  so does any character other than the digits 0 to 9.
- The running time is O(n).

---

Solution: [`remove_k_digits.mi`](remove_k_digits.mi) · Tests: [`remove_k_digits_test.mi`](remove_k_digits_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
