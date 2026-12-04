# Palindrome check in Miri

Write `is_palindrome(text)`, which returns whether `text` reads the same
forwards and backwards once everything but its letters and digits is ignored
and case is not distinguished, as in "A man, a plan, a canal: Panama!". This
is also called a valid palindrome check.

Letters and digits of every script count: accented Latin letters, Cyrillic,
Chinese characters. Spaces, punctuation, symbols and emoji are skipped.
Accented and unaccented letters are different letters (`é` is not `e`). A text
with no letter or digit, the empty text included, is a palindrome.

The cost must be linear in the number of characters.

---

Solution: [`is_palindrome.mi`](is_palindrome.mi) · Tests: [`is_palindrome_test.mi`](is_palindrome_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
