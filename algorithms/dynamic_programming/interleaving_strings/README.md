# Interleaving strings in Miri

Write `is_interleaving(first, second, merged)`, which returns whether `merged`
can be formed by interleaving two texts: taking every character of `first`
and of `second`, each text's characters in their own order, mixed in any
way. `"aadbbcbcac"` is an interleaving of `"aabcc"` and `"dbbca"`.

- A character may come from either text when both offer it: `"aaba"`
  interleaves `"aa"` and `"ab"`.
- The lengths must add up; empty texts are allowed on every side.
- A character is one Unicode character, not one byte; comparison is exact.
- Use dynamic programming over prefixes in O(n * m) time for texts of n and m
  characters, keeping a single row of the table: O(m) space.

---

Solution: [`interleaving_strings.mi`](interleaving_strings.mi) · Tests: [`interleaving_strings_test.mi`](interleaving_strings_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
