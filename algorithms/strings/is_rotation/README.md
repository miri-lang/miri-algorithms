# String rotation check in Miri

Write `is_rotation(candidate, text)`, which returns whether `candidate` is a
rotation of `text`: the same text with some of its leading characters moved,
in order, to its end. "erbottlewat" is a rotation of "waterbottle"; "acb" is
not a rotation of "abc".

- Moving none or all of the characters leaves the text as it was, so every
  text is a rotation of itself, the empty text included.
- Texts of different lengths are never rotations of each other.
- Characters are kept whole: an accented letter, a Cyrillic or CJK character
  or an emoji is one character.

The cost must be linear in the length of the texts.

---

Solution: [`is_rotation.mi`](is_rotation.mi) · Tests: [`is_rotation_test.mi`](is_rotation_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
