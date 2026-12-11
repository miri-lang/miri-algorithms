# Aho–Corasick string matching in Miri

Also called multi-pattern string matching. Write `find_all(text, patterns)`,
which finds every occurrence of every pattern in a text at once, and returns
them as pairs of a position and a pattern index.

- The position is where the occurrence starts, counted in characters, so an
  accented letter, a CJK character or an emoji is one position.
- The result is in ascending order of position, and at one position in
  ascending order of pattern index. A pattern that occurs more than once,
  overlapping occurrences included, is reported at each of them. Two equal
  patterns are both reported.
- A pattern longer than the text is not found. Nothing matches when the list of
  patterns is empty.
- An empty pattern is found at every position of the text, the end included,
  so an empty text has one match of the empty pattern, at position 0.

The patterns are searched for together, so the text is read once however many
patterns there are. The list of patterns passed in is left as it was.

---

Solution: [`aho_corasick.mi`](aho_corasick.mi) · Tests: [`aho_corasick_test.mi`](aho_corasick_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
