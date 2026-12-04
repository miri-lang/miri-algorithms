# Palindromic numbers in Miri

A palindromic number, or numeric palindrome, is a number whose decimal digits
read the same forwards and backwards: 121, 9009, 12321. Write
`is_palindrome(n)`, which returns whether `n` is one, using arithmetic on the
number rather than its text.

Every single digit, 0 included, is a palindrome. A negative number is not,
since its minus sign has no mirror, and no number ending in 0 is, except 0
itself.

The function must be correct for every integer. Reversing all the digits of a
large integer can give a number larger than any integer, so it must reach its
answer without ever forming that reversal. It takes time proportional to the
number of digits and constant extra space.

---

Solution: [`palindromic_numbers.mi`](palindromic_numbers.mi) · Tests: [`palindromic_numbers_test.mi`](palindromic_numbers_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
