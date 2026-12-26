# Langton's ant in Miri

Langton's ant is a two-dimensional Turing machine invented by Chris Langton in
1986. An ant walks a grid that starts entirely white. Its rules depend only on
the colour of the cell it stands on: on a white cell it turns a quarter to the
right, on a black cell a quarter to the left. Then it flips that cell's colour
and steps forward one cell. The rules are simple, yet from a blank start the
ant wanders in an irregular pattern for about ten thousand steps and then falls
into a "highway": a motif that repeats every 104 steps and moves the ant
steadily across the grid. Write the simulation for the Miri programming
language, a statically typed, natively compiled programming language with
first-class GPU programming.

The grid has no edge: the ant can walk as far as it needs, so only the black
cells are stored, as a set of (row, column) pairs. Rows grow downwards and
columns to the right. The ant starts at (0, 0) facing North, on an all-white
grid. Its heading is one of four directions, `North`, `East`, `South` and
`West`, and a quarter turn clockwise moves it from one to the next. The program
provides:

- `start()`, which returns the world before any step.
- `step(world)`, which returns the world one step later. The ant turns according
  to the colour of its cell, flips that cell, and then moves.
- `world_after(steps)`, which returns the world `steps` steps after the start.
  Zero steps returns the start itself. A negative count returns `Result.Err`.

The world passed in is never changed, so a world can be kept and stepped from
more than once. The world holds the ant's position and heading and the set of
black cells, and the number of black cells is the size of that set.

From the start the ant paints a 2 by 2 block in four steps and returns to its
starting cell, then continues. At step 10 000 it has painted 720 cells, and
from there every 104 steps it moves two rows down and two columns left, paints
12 more cells, and keeps its heading.

The cost is O(s) expected time for `s` steps, since each step is one set lookup
and one update, and O(s) space for the black cells painted.

---

Solution: [`langtons_ant.mi`](langtons_ant.mi) · Tests: [`langtons_ant_test.mi`](langtons_ant_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
