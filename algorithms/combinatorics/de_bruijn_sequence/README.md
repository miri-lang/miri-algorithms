# de Bruijn sequence in Miri

Write `de_bruijn_sequence(alphabet, length)`, which returns a de Bruijn sequence
of order `length` over `alphabet`: a cyclic list of symbols in which every
word of `length` symbols appears exactly once when read around the cycle. It
is written B(k, n) for an alphabet of k symbols and words of length n, and it
has k^n symbols. Build it with the recursive construction of Fredricksen,
Kessler and Maiorana (the "db" algorithm), which fills a word position by
position and records each prefix whose period divides the word length. Return
the lexicographically least sequence, comparing symbols by their position in
`alphabet`.

- `alphabet` is a list of the symbols, and the result is a list of the same
  symbols. The symbols should be distinct.
- `length` must be at least 1.
- The result is `None` when the alphabet is empty, since no word can be formed.
- The alphabet is never changed.

For a binary alphabet of three digits the sequence is 00010111, and for words of
length 1 over `[7, 8, 9]` it is the alphabet itself.

The cost is O(k^n) time, amortized constant per symbol, and O(k^n) space for
the sequence.

---

Solution: [`de_bruijn_sequence.mi`](de_bruijn_sequence.mi) · Tests: [`de_bruijn_sequence_test.mi`](de_bruijn_sequence_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
