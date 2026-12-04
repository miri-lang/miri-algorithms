# Longest common subsequence in Miri

Write `longest_common_subsequence(first, second)`, which returns a longest
common subsequence of two texts, also called the LCS: a text whose characters
appear in both, in the same order, not necessarily next to each other.

- Return the subsequence itself, not only its length. When several are
  equally long, return any one of them.
- A character is one Unicode character, not one byte, and comparison is
  exact: `"naïve café"` and `"naive cafe"` share `"nave caf"`, and letter
  case matters.
- Two texts with no character in common, or an empty text, give the empty
  text.
- Use dynamic programming over prefixes in O(n * m) time for texts of n and m
  characters. Keep the whole O(n * m) table, since reading back the
  subsequence walks through it.

---

Solution: [`longest_common_subsequence.mi`](longest_common_subsequence.mi) · Tests: [`longest_common_subsequence_test.mi`](longest_common_subsequence_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
