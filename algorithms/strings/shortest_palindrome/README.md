# Shortest palindrome in Miri

Write `shortest_palindrome(text)`, which returns the shortest palindrome that
begins with characters added in front of `text`, adding as few characters as
possible. "abcd" gives "dcbabcd"; "aacecaaa" gives "aaacecaaa"; "ab" gives
"bab".

- A text that is already a palindrome is returned unchanged, and so is any
  single character.
- The empty text gives the empty text.
- Only characters added at the front are allowed: the text itself always
  appears at the end of the answer.
- Characters are whole: an accented letter, a CJK character or an emoji is one
  character, and "éa" gives "aéa".

The cost must be linear in the length of the text.

---

Solution: [`shortest_palindrome.mi`](shortest_palindrome.mi) · Tests: [`shortest_palindrome_test.mi`](shortest_palindrome_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
