# Conway's Game of Life in Miri

Conway's Game of Life is a zero-player game devised by the mathematician John
Horton Conway in 1970. A grid of cells is either alive or dead, and every
generation follows from the one before by the same local rules, applied to
every cell at once. Its patterns are famous: a blinker oscillates, a block
stays still, and a glider travels across the grid. Write the simulation in the
Miri programming language, a statically typed, natively compiled programming
language with first-class GPU programming.

The world is a rectangle of cells, `height` rows by `width` columns, stored as
a `Grid`. Cells outside the rectangle are dead, so nothing wraps round and a
pattern that reaches an edge loses the cells that would have lived beyond it.
The next generation is decided from the current one, for every cell at once,
by these rules:

- A live cell with two or three live neighbours stays alive.
- A live cell with fewer than two live neighbours dies of isolation.
- A live cell with more than three live neighbours dies of overcrowding.
- A dead cell with exactly three live neighbours comes alive.

A neighbour is one of the eight cells around a cell, the diagonals included.
The program provides:

- `grid_from_rows(rows)`, which builds a grid from a list of rows of booleans,
  `true` for a live cell. It returns `Result.Err` when the rows do not all have
  the same length. A list with no rows gives an empty grid.
- `next_generation(grid)`, which returns the grid one generation later.
- `generations(grid, steps)`, which returns the grid `steps` generations later.
  Zero steps returns the grid unchanged. A negative count returns
  `Result.Err`.
- `population(grid)`, which returns how many cells are alive.

The grid passed in is never changed; each generation is a new grid. An empty
grid stays empty, and a single live cell dies in one generation.

The cost is O(h × w) time for each generation of an `h` by `w` grid, since each
cell looks at its eight neighbours, and O(h × w) space for the new generation.

---

Solution: [`game_of_life.mi`](game_of_life.mi) · Tests: [`game_of_life_test.mi`](game_of_life_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
