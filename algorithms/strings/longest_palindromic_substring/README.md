# Longest palindromic substring in Miri

Write `longest_palindromic_substring(text)`, which returns the longest run of
consecutive characters of `text` that reads the same backwards as forwards.
"babad" gives "bab"; "cbbd" gives "bb"; "racecar" gives itself.

- A palindrome may have an odd or an even number of characters, so "abba" and
  "aba" both count.
- When several palindromes have the greatest length, return the one that
  starts first. "abcab" has no palindrome longer than one character, so it
  gives "a".
- The empty text gives the empty text.
- Characters are compared whole: an accented letter, a CJK character or an
  emoji is one character, and "été" is a palindrome.

The cost must be no more than quadratic in the length of the text.

---

Solution: [`longest_palindromic_substring.mi`](longest_palindromic_substring.mi) · Tests: [`longest_palindromic_substring_test.mi`](longest_palindromic_substring_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
