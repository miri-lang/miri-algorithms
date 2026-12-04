# Longest common substring in Miri

Write `longest_common_substring(first, second)`, which returns a longest run
of consecutive characters that both texts contain, also called the longest
common factor, together with where it starts in each text.

- Return a `CommonSubstring` holding `text`, `first_start` and
  `second_start`: the substring and its position in each text, counted in
  characters from zero.
- Of several equally long substrings, return the one that ends first in
  `first`, and of those, the one that ends first in `second`.
- Two texts with no character in common, or an empty text, give the empty
  substring at position zero in both.
- A character is one Unicode character, not one byte; comparison is exact.
- Use dynamic programming in O(n * m) time for texts of n and m characters,
  keeping only two rows of the table: O(m) space.

---

Solution: [`longest_common_substring.mi`](longest_common_substring.mi) · Tests: [`longest_common_substring_test.mi`](longest_common_substring_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
