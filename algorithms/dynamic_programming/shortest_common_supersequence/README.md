# Shortest common supersequence in Miri

Write `shortest_common_supersequence(first, second)`, which returns the
shortest text that has both texts as subsequences: a text containing `first`
and `second` as subsequences, each character of a subsequence taken in order
but not necessarily next to the one before it. This is the shortest common
supersequence (SCS) problem, the counterpart of the longest common subsequence.

- The length of the answer is the length of `first` plus the length of
  `second` minus the length of their longest common subsequence: characters
  that both texts can share are written once.
- Among the shortest texts, return the one the following walk writes. Start
  at the first characters of both texts. When they are equal, write that
  character once and move past both. When they differ, write the character of
  `first` if skipping it keeps at least as long a common subsequence of the
  rest, and otherwise the character of `second`. When one text is used up,
  write the rest of the other.
- A text with the other empty gives the other text; two empty texts give the
  empty text. Texts with no character in common give `first` followed by
  `second`.
- Characters are compared exactly, and positions count characters, not bytes.
- Time O(n * m) and space O(n * m) for texts of n and m characters.

---

Solution: [`shortest_common_supersequence.mi`](shortest_common_supersequence.mi) · Tests: [`shortest_common_supersequence_test.mi`](shortest_common_supersequence_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
