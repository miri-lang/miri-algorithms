# Manacher's algorithm in Miri

Manacher's algorithm, published by Glenn Manacher, finds every palindrome of a
text in linear time. This page asks for the three answers it gives: the radius
of the palindromes at each centre, the longest palindromic substring, and how
many palindromic substrings there are. Write them as the functions below.

- `odd_radii(text)` returns, for each position `i`, the largest `r` such that
  the `2r - 1` characters from `i - r + 1` to `i + r - 1` form a palindrome.
  "abacaba" gives `[1, 2, 1, 4, 1, 2, 1]`.
- `even_radii(text)` returns, for each position `i`, the largest `r` such that
  the `2r` characters from `i - r` to `i + r - 1` form a palindrome, 0 when
  none does. The position before the first character has radius 0. "abba"
  gives `[0, 0, 2, 0]`.
- `longest_palindrome(text)` returns the longest palindromic substring. When
  several have the greatest length, the one that starts first is returned.
  "babad" gives "bab"; the empty text gives the empty text.
- `count_palindromes(text)` returns how many palindromic substrings the text
  has, counting each by its position: "aaa" has six, the three single
  characters, "aa" twice and "aaa".

Positions count characters: an accented letter, a CJK character or an emoji is
one position, and "日本本日語" has the palindrome "日本本日".

The cost must be linear in the length of the text.

---

Solution: [`manacher.mi`](manacher.mi) · Tests: [`manacher_test.mi`](manacher_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
