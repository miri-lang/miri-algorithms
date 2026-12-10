# Rat in a maze in Miri

Write `rat_in_a_maze(maze)`, which returns every path a rat can take through
a maze from its top left cell to its bottom right cell, found by
backtracking.

- `maze` is a list of rows of equal length; `true` marks an open cell and
  `false` a wall.
- The rat steps down, left, right or up, one cell at a time, only into open
  cells, and never enters a cell twice on one path.
- Write a path as the letters of its steps: `D` down, `L` left, `R` right,
  `U` up. Return all the paths, each once, in alphabetical order. In the maze
  below, where `.` is open and `#` is a wall, the paths are `DDRDRR` and
  `DRDDRR`:

  ```
  .###
  ..#.
  ..##
  #...
  ```

- There is no path when the first or the last cell is a wall, or when the
  maze has no cells. A maze of one open cell has one path, the empty string.
- Leave the caller's maze unchanged.

---

Solution: [`rat_in_a_maze.mi`](rat_in_a_maze.mi) · Tests: [`rat_in_a_maze_test.mi`](rat_in_a_maze_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
