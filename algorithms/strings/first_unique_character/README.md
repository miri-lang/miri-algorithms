# First unique character in Miri

Write `first_unique_character(text)`, which returns the position of the first
character of `text` that occurs in it exactly once, or `None` when there is no
such character. In "loveleetcode" it is the `v` at position 2. This is also
called the first non-repeating character.

Positions count characters from zero, not bytes: in "ééx" the answer is 2.
Characters are Unicode code points compared exactly, so case and accents
count. An empty text, and a text in which every character repeats, give
`None`.

The cost must be linear in the number of characters.

---

Solution: [`first_unique_character.mi`](first_unique_character.mi) · Tests: [`first_unique_character_test.mi`](first_unique_character_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
