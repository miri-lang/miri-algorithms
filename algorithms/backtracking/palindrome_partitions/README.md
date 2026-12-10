# Palindrome partitions in Miri

Write `palindrome_partitions(text)`, which finds every way to cut a text into
pieces that are all palindromes, pieces that read the same forwards and
backwards. The problem is also called palindrome partitioning.

- Return every partition as a list of its pieces, in order, so that joining
  the pieces gives back `text`.
- Return the partitions in lexicographic order of their pieces' lengths: the
  first cuts the text into single characters, and among the rest a shorter
  first piece comes first. `palindrome_partitions("aab")` is
  `[["a", "a", "b"], ["aa", "b"]]`.
- A character is one Unicode code point, compared exactly, so `"A"` and
  `"a"` differ and `"日日本"` starts with the palindrome `"日日"`.
- The empty text has one partition, into no pieces.
- Decide first, for every stretch of the text, whether it is a palindrome,
  in O(n^2) time and space for n characters, so that the backtracking search
  never checks a piece again. A text of n equal characters has 2^(n-1)
  partitions, so the search is O(n * 2^n) in the worst case.

---

Solution: [`palindrome_partitions.mi`](palindrome_partitions.mi) · Tests: [`palindrome_partitions_test.mi`](palindrome_partitions_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
