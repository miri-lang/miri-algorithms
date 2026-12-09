# Flood fill in Miri

Flood fill is the paint-bucket tool of a drawing program, also called seed
fill. An image is a grid of colours given as a list of rows, each row a list
of `int` colours of the same length; `image[r][c]` is the colour of the cell
in row `r`, column `c`, both counted from zero.

Write `flood_fill(image, row, column, colour)`. It returns a copy of the
image in which the cell at `row`, `column` is painted `colour`, together with
every cell that can be reached from it by stepping up, down, left or right
through cells of the starting cell's original colour. Cells that meet only at
a corner are not connected. Every other cell keeps its colour, and the
caller's image is left unchanged.

When the starting cell already has `colour`, the image is returned as it is.
The starting cell must lie inside the image. Colours are any `int` values,
negative ones included.

The fill runs in O(rows × columns) time and must not recurse once per cell,
so that a region as large as the whole image can be filled.

---

Solution: [`flood_fill.mi`](flood_fill.mi) · Tests: [`flood_fill_test.mi`](flood_fill_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
