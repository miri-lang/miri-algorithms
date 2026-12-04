# Word break in Miri

Write `word_break(text, dictionary)`, which decides whether a text can be cut
into words that all come from a dictionary, and returns the words of one such
cut. The problem is also called word segmentation.

- `dictionary` is a set of words. A word may be used any number of times; the
  empty word is never used.
- Return the words in order, so that joining them gives back `text`, or
  `None` when the text cannot be cut that way. When several cuts exist, any
  one of them may be returned. The empty text is cut into no words.
- A character is one Unicode code point, compared exactly, and positions
  count characters: `"日本語テキスト"` cuts into `"日本語"` and `"テキスト"`.
- Use dynamic programming over the positions of the text, trying only words
  as long as the dictionary's longest, and keep one row: O(n) space for a
  text of n characters, while still returning the words.

---

Solution: [`word_break.mi`](word_break.mi) · Tests: [`word_break_test.mi`](word_break_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
