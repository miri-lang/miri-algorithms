# Suffix array in Miri

A suffix of a text is the text from some position to its end. The suffix
array lists the starting position of every suffix, in the order the suffixes
sort. Write `suffix_array(text)`, which returns that list.

- The suffixes are ordered character by character, by code point, so a shorter
  suffix that is the start of a longer one comes first: in `"abab"` the suffix
  `"ab"` starts at position 2 and comes before `"abab"` at position 0.
- A position counts characters, not bytes, so an accented letter or a CJK
  character is one position.
- The result has one entry per character of the text, and an empty text gives
  the empty list.

The text passed in is left as it was.

---

Solution: [`suffix_array.mi`](suffix_array.mi) · Tests: [`suffix_array_test.mi`](suffix_array_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
