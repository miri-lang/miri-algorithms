# Integer to Roman numerals in Miri

Write `integer_to_roman(number)`, which writes a whole number in Roman
numerals, also called converting a number to Roman numerals.

The seven symbols are I (1), V (5), X (10), L (50), C (100), D (500) and
M (1000). A numeral is a sum of symbols written from the largest down, in the
standard form: no symbol is repeated four times, and four and nine of each
place are written by putting a smaller symbol before a larger one, which
subtracts it: IV (4), IX (9), XL (40), XC (90), CD (400), CM (900). So 1994
is MCMXCIV and 3999 is MMMCMXCIX.

The number must lie between 1 and 3999: zero has no numeral, and 4000 would
need a symbol for 5000. The numeral uses only the seven ASCII capital
letters, never the Unicode characters that stand for whole Roman numbers.

The work is bounded by the longest numeral, fifteen symbols for 3888: O(1)
time and space.

---

Solution: [`integer_to_roman.mi`](integer_to_roman.mi) · Tests: [`integer_to_roman_test.mi`](integer_to_roman_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
