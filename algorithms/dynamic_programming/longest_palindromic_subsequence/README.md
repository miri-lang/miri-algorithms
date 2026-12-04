# Longest palindromic subsequence in Miri

Write `longest_palindromic_subsequence(text)`, which returns a longest
palindrome that can be read out of a text by skipping characters: a text that
reads the same in both directions, whose characters appear in `text` in
order, not necessarily next to each other.

- Return the palindrome itself, not only its length. When several are equally
  long, return any one of them: `"bbbab"` gives `"bbbb"`.
- A character is one Unicode character, not one byte, and comparison is
  exact, so letter case matters.
- An empty text gives the empty text; any single character is a palindrome.
- Use dynamic programming over stretches of the text in O(n^2) time. Keep the
  whole O(n^2) table, since reading back the palindrome walks through it.

---

Solution: [`longest_palindromic_subsequence.mi`](longest_palindromic_subsequence.mi) · Tests: [`longest_palindromic_subsequence_test.mi`](longest_palindromic_subsequence_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
