# Roman numerals to integer in Miri

Write `roman_to_integer(numeral)`, which reads a Roman numeral and returns the
number it stands for, also called converting Roman numerals to a number. It
returns `None` when the text is not a Roman numeral in the standard form.

The seven symbols are I (1), V (5), X (10), L (50), C (100), D (500) and
M (1000). The standard form writes symbols from the largest down, never
repeats a symbol four times, and writes four and nine of each place by
putting a smaller symbol before a larger one, which subtracts it: IV (4),
IX (9), XL (40), XC (90), CD (400), CM (900). So MCMXCIV is 1994.

The reading is strict: anything the standard form would write differently is
refused, such as IIII, IC, VX or CMC, and so is any value above 3999. Only
the seven ASCII capital letters are symbols: lower case, spaces, punctuation
and the Unicode characters that stand for whole Roman numbers (such as Ⅻ)
make the text invalid. Empty text is not a numeral.

It reads each character once, O(n) time for n characters, with constant
extra space; a very long text is refused as soon as its value passes 3999.

---

Solution: [`roman_to_integer.mi`](roman_to_integer.mi) · Tests: [`roman_to_integer_test.mi`](roman_to_integer_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
