# Shortest path in a grid in Miri

Find the fewest steps through a maze: the shortest path between two cells of
a grid, where some cells are open and some are walls. This is breadth-first
search on a grid graph.

The grid is a list of rows, each row a list of `bool` of the same length;
`grid[r][c]` is `true` when the cell in row `r`, column `c` is open and
`false` when it is a wall. A step moves from an open cell to an open cell
directly above, below, left or right of it; it never moves diagonally, onto a
wall or off the grid. Every step costs the same.

Define a `Cell` struct with fields `row` and `column`, both counted from zero,
and write `shortest_path_length(grid, start, goal)`. It returns the number of
steps on a shortest route from `start` to `goal`, or `None` when there is no
route. A start or goal that is a wall has no route; a start equal to the goal
is `Some(0)` steps away when it is open. Both cells must lie inside the grid.

The search runs in O(rows × columns) time.

---

Solution: [`shortest_path_in_grid.mi`](shortest_path_in_grid.mi) · Tests: [`shortest_path_in_grid_test.mi`](shortest_path_in_grid_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
