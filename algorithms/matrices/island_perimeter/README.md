# Island perimeter in Miri

The perimeter of an island is the length of its coast: the number of unit
sides of land cells that face water or the edge of the map. It is also called
the boundary length of a region. Write `island_perimeter(grid)` for the Miri
programming language, a statically typed, natively compiled programming language
with first-class GPU programming.

The grid is a list of rows of booleans, where `true` is land and `false` is
water. Two land cells are joined when they share a side; cells that touch only
at a corner do not. The function returns `Result.Ok` with the total number of
sides of land cells that face water or lie off the edge of the grid. A single
land cell has perimeter 4, two land cells sharing a side have perimeter 6, and a
2 by 2 block has perimeter 8.

Several islands are summed. Water enclosed by land, a lake, counts too: its
sides separate land from water just as the outer coast does. A grid with no
land, a grid with no rows and a grid whose rows have no cells all have perimeter
0. Rows of different lengths are not a map, and the function returns
`Result.Err` with the message `"row R has C cells, expected N"`, where `R` is the
first row whose length differs from the length of row 0, `C` is its length and
`N` is the length of row 0. The input is not changed.

The perimeter is found in one pass over the cells, in O(rows × columns) time,
with O(1) space beyond the input.

---

Solution: [`island_perimeter.mi`](island_perimeter.mi) · Tests: [`island_perimeter_test.mi`](island_perimeter_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
