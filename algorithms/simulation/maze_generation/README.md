# Maze generation in Miri

A perfect maze is a maze with exactly one route between any two cells, so it has
no loops and no closed-off areas. A common way to make one is randomised
depth-first search, also called the recursive backtracker: walk from cell to cell
at random through unvisited cells, and back up when a cell has no unvisited
neighbour. Write `generate_maze(rows, columns, random)` and `render(maze)` for the Miri
programming language, a statically typed, natively compiled programming language
with first-class GPU programming.

The grid has `rows` rows and `columns` columns of cells, numbered from 0 in
reading order. The walk starts at cell 0. The source of randomness is an
argument: `random(draw, bound)` returns a number from 0 up to `bound - 1` for the
draw with the given number, counting the draws from 0. The same source must always
give the same maze. A walk must not recurse, however large the grid is. The file
also provides `seeded_choice(seed, draw, bound)`, a source built from a seed.

The maze is a `Maze` value that records, for each cell, whether it has an open
passage to the cell on its east and to the cell below it. `is_open(maze, index,
direction)` says whether a side of a cell is open, and a side on the outer edge
is never open. `generate_maze` returns `Result.Ok` with the maze, and
`Result.Err` with a message when `rows` or `columns` is below 1. A source that
returns a number outside its range stops the program.

`render(maze)` draws the maze as text. Walls are `+`, `-` and `|`, and an
open passage is a space. Each cell is three characters wide.

The cost is O(r × c) time and space for a grid of r rows and c columns.

---

Solution: [`maze_generation.mi`](maze_generation.mi) · Tests: [`maze_generation_test.mi`](maze_generation_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
