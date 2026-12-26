# Distinct subsequences in Miri

Write two functions that count subsequences, the characters of a text read in
their original order but not necessarily next to each other.

- `count_pattern_occurrences(text, pattern)` returns the number of ways
  `pattern` occurs as a subsequence of `text`: the number of sets of positions
  in `text` whose characters, in order, spell `pattern`. Occurrences are told
  apart by their positions, so `"aa"` occurs in `"aaa"` three times. The empty
  pattern occurs once, and a pattern longer than the text occurs zero times.
  This is the number of ways to delete characters from `text` to leave
  `pattern`, counted by which characters are deleted.
- `count_distinct_subsequences(text)` returns the number of different texts
  that can be read from `text` by deleting characters, the empty text included.
  Texts that can be read in several ways are counted once: `"aba"` has seven,
  namely the empty text, `"a"`, `"b"`, `"aa"`, `"ab"`, `"ba"` and `"aba"`.
- Both counts can be exponential in the length of the text, so both are taken
  modulo 1000000007.
- Characters are compared exactly, and positions count characters, not bytes.
- Time O(n * m) for `count_pattern_occurrences` with a text of n and a pattern
  of m characters, O(n) map operations for `count_distinct_subsequences`.
  Space O(m) and O(n) respectively.

---

Solution: [`distinct_subsequences.mi`](distinct_subsequences.mi) · Tests: [`distinct_subsequences_test.mi`](distinct_subsequences_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
