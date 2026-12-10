# Word search in Miri

Write `word_search(board, word)`, which decides whether a word can be traced
on a grid of letters and returns the cells it runs through, found by
backtracking.

- `board` is a list of rows; each character of a row is one cell. A trail
  steps between cells that share a side (up, down, left or right) and uses
  no cell twice. It spells the word when its cells, in order, hold the
  word's characters.
- Return the trail as a list of (row, column) pairs numbered from zero, or
  `None` when no trail spells the word. On the board `ABCE`, `SFCS`, `ADEE`
  the word `ABCCED` runs through (0, 0), (0, 1), (0, 2), (1, 2), (2, 2),
  (2, 1), and `ABCB` cannot be traced because it would reuse a cell.
- When several trails spell the word, return the first: the one whose cells,
  compared one by one by row and then by column, come first.
- The empty word has the empty trail. A character is one Unicode code point,
  compared exactly, so `a` does not match `A`.
- Leave the caller's board unchanged.

---

Solution: [`word_search.mi`](word_search.mi) · Tests: [`word_search_test.mi`](word_search_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
