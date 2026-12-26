# Rope in Miri

Write `Rope`, a rope: text kept as a binary tree of pieces, so that edits in
the middle of a long text do not copy the whole text. Also called a cord or a
rope data structure. Positions count characters, not bytes. Text changes in
place as the rope is edited.

- `Rope(text)` creates a rope that holds `text`. The empty string is allowed.
- `length()` returns the number of characters.
- `to_text()` returns the whole text.
- `character_at(position)` returns the character at `position` as a one-character
  string, or `None` when the position lies outside the rope.
- `insert(position, text)` inserts `text` so that it starts at `position`, which
  may be the length of the rope to append. Inserting empty text changes nothing.
  A position outside the rope stops the program.
- `delete(start, end)` removes the characters from `start` up to but not
  including `end`. An empty range changes nothing. A range outside the rope
  stops the program.
- `split(position)` removes the characters from `position` to the end and
  returns them as a new rope. The rope keeps the characters before `position`.
- `concatenate(other)` appends the text of `other`. `other` is left unchanged.
- `is_valid()` answers whether the tree is consistent: each leaf's weight is the
  length of its text, each internal node's weight is the length of its left
  subtree, and the total length is right.

`character_at` takes time proportional to the depth of the tree. `insert` and
`delete` take time proportional to the depth, plus the length of the text they
add. `split` and `to_text` take time proportional to the length of the text.
`concatenate` takes time proportional to the size of `other`.

Each internal node stores the length of its left subtree, which is what lets a
position be found by walking down the tree, subtracting as it goes right.

---

Solution: [`rope_in_place.mi`](rope_in_place.mi) · Tests: [`rope_in_place_test.mi`](rope_in_place_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
