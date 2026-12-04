# Is subsequence in Miri

Write `is_subsequence(candidate, text)`, which returns whether `candidate` can
be obtained from `text` by deleting some of its characters, possibly none,
without changing the order of the characters that remain. "ace" is a
subsequence of "abcde"; "aec" is not.

- The empty text is a subsequence of every text, the empty text included.
- A character that appears several times in the candidate needs as many
  copies, in order, in the text.
- Characters are compared whole: an accented letter, a Cyrillic or CJK
  character or an emoji is one character, never a run of bytes.

The cost must be linear in the lengths of the two texts.

---

Solution: [`is_subsequence.mi`](is_subsequence.mi) · Tests: [`is_subsequence_test.mi`](is_subsequence_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
