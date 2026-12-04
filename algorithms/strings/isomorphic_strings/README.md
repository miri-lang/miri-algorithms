# Isomorphic strings in Miri

Write `isomorphic_strings(first, second)`, which returns whether `second` can
be obtained from `first` by replacing characters consistently: every copy of a
character is replaced by the same character, and no two different characters
are replaced by the same one. A character may be replaced by itself. "egg" and
"add" are isomorphic, and so are "paper" and "title"; "foo" and "bar" are not,
and neither are "ab" and "cc".

- Texts of different lengths are never isomorphic; two empty texts are.
- The relation is symmetric: the answer is the same with the texts swapped.
- Characters are compared whole: an accented letter, a Cyrillic or CJK
  character or an emoji is one character.

The cost must be linear in the length of the texts.

---

Solution: [`isomorphic_strings.mi`](isomorphic_strings.mi) · Tests: [`isomorphic_strings_test.mi`](isomorphic_strings_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
