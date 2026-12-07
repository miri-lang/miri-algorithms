# Gap buffer in Miri

Write `GapBuffer`, the text buffer behind many editors: a text with a cursor,
stored as one list of characters with a gap of free slots at the cursor, so
that typing and deleting at the cursor are cheap.

- `insert(text)` inserts text at the cursor and leaves the cursor after it,
  in amortized O(1) per character.
- `delete_before()` removes and returns the character before the cursor (a
  backspace), or `None` when the cursor is at the start.
- `delete_after()` removes and returns the character after the cursor, or
  `None` when the cursor is at the end.
- `move_to(position)` moves the cursor, in time proportional to the distance
  moved. A position below zero or past the end of the text stops the program.
- `cursor()`, `length()` and `text()` return the cursor position, the number
  of characters and the whole text.

Positions count characters, not bytes: 0 is before the first character and
`length()` after the last. A new buffer is empty with the cursor at 0.

---

Solution: [`gap_buffer.mi`](gap_buffer.mi) · Tests: [`gap_buffer_test.mi`](gap_buffer_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
