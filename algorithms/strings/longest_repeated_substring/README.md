# Longest repeated substring in Miri

Also called the longest repeat, or the longest substring that appears twice.
Write `longest_repeated_substring(text)`, which returns the longest substring
of a text that occurs at least twice. The two occurrences may overlap, so
`"aaaa"` repeats `"aaa"`.

- The result is `None` when no character occurs twice, including for an empty
  text and a text of a single character.
- Where several substrings tie for the greatest length, the one whose first
  occurrence starts earliest in the text is returned. In `"yzababyz"` both
  `"yz"` and `"ab"` repeat, and `"yz"` is returned, since it starts at 0.
- Positions and lengths count characters, not bytes, so an accented letter or a
  CJK character is one character.

The text passed in is left as it was.

---

Solution: [`longest_repeated_substring.mi`](longest_repeated_substring.mi) · Tests: [`longest_repeated_substring_test.mi`](longest_repeated_substring_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
