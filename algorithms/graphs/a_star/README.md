# A* search in Miri

A* search (also written A* and pronounced "A star") finds a shortest route
between two cells of a grid, where some cells are walls. It is breadth-first
search guided by an estimate of the distance still to go, so it usually
explores far fewer cells than breadth-first search on the same grid. It is
the standard search for paths in games and robot navigation.

The grid is a list of rows, each row a list of `bool` of the same length:
`grid[r][c]` is `true` when the cell in row `r`, column `c` is open and
`false` when it is a wall. A step moves from an open cell to an open cell
directly above, below, left or right of it. Diagonal steps are not allowed,
and every step costs the same.

Define a `Cell` struct with fields `row` and `column`, both counted from zero,
and a `Route` struct with fields `steps`, the number of steps taken, and
`cells`, the cells passed from the start to the goal with both ends included.
Write `a_star(grid, start, goal, heuristic)`. The `heuristic` argument is a
function of two cells that estimates the number of steps from the first to
the second. It must never be larger than the true number of steps, and the
Manhattan distance (the rows and columns between two cells added together)
is one such estimate on this grid. A heuristic that always returns `0` is
also allowed; it makes the search no smarter than breadth-first search.

The function returns the shortest `Route` from `start` to `goal`, or `None`
when no route exists. A start or goal that is a wall has no route. A start
equal to the goal is a route of zero steps through that one cell. Both cells
must lie inside the grid. Where two routes have the same length, either may
be returned.

The search runs in O(V log V) time for V open cells, if the heuristic takes
constant time.

---

Solution: [`a_star.mi`](a_star.mi) · Tests: [`a_star_test.mi`](a_star_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
