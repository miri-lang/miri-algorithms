# Least rotation in Miri

Write two functions about the rotations of a text. A rotation moves some
characters from the front of the text to its end: "abcab" rotated by two is
"cabab". The least rotation is the one that comes first in dictionary order.
This is also called the minimum rotation, and Booth's algorithm finds it.

- `least_rotation_start(text)` returns the index at which the least rotation
  starts, counting characters from zero. When several rotations are equal, the
  least index is returned. "banana" gives 5, because its least rotation,
  "abanan", starts there; "abab" gives 0. The empty text has no rotation, so it
  gives nothing.
- `least_rotation(text)` returns that rotation. "banana" gives "abanan"; the
  empty text gives the empty text.

Characters are compared whole, in code point order: "a" comes before "é", and
"日" comes before "本". So "éa" gives "aé".

The cost must be linear in the length of the text.

---

Solution: [`minimal_rotation.mi`](minimal_rotation.mi) · Tests: [`minimal_rotation_test.mi`](minimal_rotation_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
