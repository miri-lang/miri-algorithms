# Longest common prefix array in Miri

Also called the LCP array of a text, or Kasai's algorithm after its author.
Write `lcp_array(text)`, which lists the suffixes of a text in sorted order and
gives, for each one, how many leading characters it shares with the suffix
before it.

- The suffixes are sorted character by character, by code point, as in the
  suffix array of a text.
- The entry for the first suffix is 0, since no suffix comes before it.
- Lengths count characters, not bytes, so an accented letter or a CJK
  character shares one unit.
- The result has one entry per character of the text, and an empty text gives
  the empty list.

For `"banana"` the suffixes are `a`, `ana`, `anana`, `banana`, `na`, `nana`,
so the result is `[0, 1, 3, 0, 0, 2]`.

The text passed in is left as it was.

---

Solution: [`longest_common_prefix_array.mi`](longest_common_prefix_array.mi) · Tests: [`longest_common_prefix_array_test.mi`](longest_common_prefix_array_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
