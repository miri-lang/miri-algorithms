# Domino tiling in Miri

Write `domino_tilings(rows, columns)`, which counts the ways to tile a grid of
`rows` by `columns` cells with dominoes. A domino covers two cells side by side
or one above the other, so every domino is a 1 by 2 rectangle. Every cell must
be covered by exactly one domino. The problem is also called counting domino
tilings or counting perfect matchings of the grid graph.

- The result is the exact number of tilings. A count that does not fit in an
  `int` stops the program; the 8 by 8 board has 12988816 tilings and the 10 by
  10 board has 258584046368.
- A grid with no cells, either side zero, has one tiling: covering nothing.
- A grid with an odd number of cells has no tiling, so a 3 by odd grid has none.
- The counts for the two sides can be swapped: a board and its transpose have
  the same number of tilings.
- Use a broken-profile dynamic programme over the cells in reading order: the
  state is which cells of the next unfinished frontier are already covered, as
  a bit mask with one bit per column. This takes O(rows * columns * 2^columns)
  time and O(2^columns) space, so the shorter side should be the number of
  columns.
- Both sizes are at least zero; a negative size stops the program.

---

Solution: [`domino_tiling.mi`](domino_tiling.mi) · Tests: [`domino_tiling_test.mi`](domino_tiling_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
