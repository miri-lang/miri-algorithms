# Burrows–Wheeler transform in Miri

The Burrows–Wheeler transform, also called BWT, rearranges a text so that
equal characters gather in runs, which makes it easier to compress. Write
`burrows_wheeler_transform(text)` and its inverse `inverse_burrows_wheeler_transform(last_column, origin)`.

- The transform takes every rotation of the text, the text cut at each position
  and its two parts swapped, and sorts the rotations by character. It returns
  the last character of each sorted rotation, joined into `last_column`, and
  `origin`, the row where the text itself sits. The result is a `Transform`
  holding both fields.
- No end marker is used, so any text is accepted, including one that holds a
  character a marker would have used. The row is kept beside the column instead.
- Characters are whole: an accented letter, a CJK character or an emoji is one
  character, and rotations move by characters, not bytes. The rotations are
  sorted by their character codes.
- The inverse takes `last_column` and `origin` and returns the text, or an
  error when `origin` is not a row of the column.
- The empty text transforms to an empty column at origin `0`, and that pair
  inverts to the empty text. Any other origin for an empty column is an error.

For example, the transform of `banana` is `nnbaaa` with origin `3`, and the
inverse of that pair is `banana` again.

The forward transform must be correct for any text. The cost must be
O(n² log n) for a text of n characters, which compares rotations character by
character, and the inverse must be O(n log n).

---

Solution: [`burrows_wheeler_transform.mi`](burrows_wheeler_transform.mi) · Tests: [`burrows_wheeler_transform_test.mi`](burrows_wheeler_transform_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
