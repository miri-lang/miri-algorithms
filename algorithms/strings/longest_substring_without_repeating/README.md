# Longest substring without repeating characters in Miri

Write `longest_substring_without_repeating(text)`, which returns the longest
run of consecutive characters of `text` in which no character occurs twice.
"abcabcbb" gives "abc"; "pwwkew" gives "wke".

- When several runs have the greatest length, return the one that starts
  first.
- The empty text gives the empty text; a text of distinct characters gives
  itself.
- Characters are compared whole: an accented letter, a Cyrillic or CJK
  character or an emoji is one character, and "é" is a different character
  from "e". Spaces and punctuation are characters like any other.

The cost must be linear in the length of the text.

---

Solution: [`longest_substring_without_repeating.mi`](longest_substring_without_repeating.mi) · Tests: [`longest_substring_without_repeating_test.mi`](longest_substring_without_repeating_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
