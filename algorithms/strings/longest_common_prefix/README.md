# Longest common prefix in Miri

Write `longest_common_prefix(words)`, which returns the longest text that
every word of a list starts with.

- The prefix of an empty list is the empty text, and so is the prefix of any
  list that holds an empty word or words that begin differently.
- A list of one word shares that whole word.
- Words are compared character by character, not byte by byte: an accented
  letter, a Cyrillic or CJK character or an emoji is one character.

The cost must be linear in the total number of characters of the words. The
list passed in is left as it was.

---

Solution: [`longest_common_prefix.mi`](longest_common_prefix.mi) · Tests: [`longest_common_prefix_test.mi`](longest_common_prefix_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
