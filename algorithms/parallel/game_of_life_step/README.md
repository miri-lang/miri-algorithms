# Game of Life on a wrapping grid in Miri

Conway's Game of Life, also called Life, is a zero-player game devised by the
mathematician John Horton Conway in 1970. A grid of cells is either alive or
dead, and each generation follows from the one before by the same local rules,
applied to every cell at once. This task asks for the rules on a grid whose
edges are joined, so that nothing falls off an edge. Write it in the Miri
programming language, a statically typed, natively compiled programming
language with first-class GPU programming.

The world is a rectangle of cells, `height` rows by `width` columns, stored as
a `Grid`. The grid wraps at both edges, like the surface of a torus: the
column to the left of column 0 is the last column, and the row above row 0 is
the last row. The next generation is decided from the current one, for every
cell at once, by these rules:

- A live cell with two or three live neighbours stays alive.
- A live cell with fewer than two live neighbours dies of isolation.
- A live cell with more than three live neighbours dies of overcrowding.
- A dead cell with exactly three live neighbours comes alive.

A neighbour is one of the eight cells around a cell, the diagonals included.
Each of the eight offsets around a cell is counted once. On a grid only one or
two cells wide, two offsets can land on the same cell, and that cell is then
counted twice. The program provides:

- `grid_from_rows(rows)`, which builds a grid from a list of rows of booleans,
  `true` for a live cell. It returns `Result.Err` when the rows do not all have
  the same length. A list with no rows gives an empty grid.
- `next_generation(grid)`, which returns the grid one generation later.
- `generations(grid, steps)`, which returns the grid `steps` generations later.
  Zero steps returns the grid unchanged. A negative count returns
  `Result.Err`.
- `population(grid)`, which returns how many cells are alive.

The grid passed in is never changed; each generation is a new grid. An empty
grid stays empty, and a lone live cell dies in one generation.

The cost is O(h × w) time for each generation of an `h` by `w` grid, since each
cell looks at its eight neighbours, and O(h × w) space for the new generation.

What is parallel about this formulation: within one generation, the decision for
each cell reads only the previous generation and writes only that cell's
entry of the next, so every cell can be decided at the same time. The
generations themselves are sequential, since each one needs the one before it.
A solution keeps two buffers and swaps them after each generation, so the pass
that writes the next generation never reads a cell it is writing.

---

Solution: [`game_of_life_step.mi`](game_of_life_step.mi) · Tests: [`game_of_life_step_test.mi`](game_of_life_step_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
