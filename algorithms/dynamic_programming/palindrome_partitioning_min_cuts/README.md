# Palindrome partitioning with the fewest cuts in Miri

Cut a text into pieces that each read the same forwards and backwards, using
as few cuts as possible. The problem is also called palindrome partitioning
II, or minimum palindromic cuts. Write two functions:

- `palindrome_partition(text)` returns the pieces of a partition with the
  fewest pieces, in order, so that joining them gives back `text`. When
  several such partitions exist, any one of them may be returned.
- `minimum_palindrome_cuts(text)` returns how many cuts that partition takes:
  one less than its number of pieces, and zero for a text that is already a
  palindrome.

A character is one Unicode code point, compared exactly: `"шалаш"` is one
piece, and `"éee"` needs one cut. The empty text has no pieces and needs no
cut.

Use dynamic programming in O(n^2) time for a text of n characters, and keep
only O(n) of the table: the fewest pieces for every prefix and where its last
piece starts, not a table of which runs are palindromes.

---

Solution: [`palindrome_partitioning_min_cuts.mi`](palindrome_partitioning_min_cuts.mi) · Tests: [`palindrome_partitioning_min_cuts_test.mi`](palindrome_partitioning_min_cuts_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
