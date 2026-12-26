# Maximal rectangle in a binary matrix in Miri

Given a grid of cells that are each true or false, the maximal rectangle is the
largest axis-aligned block of cells that are all true. It is the answer to
questions such as the largest square of free seats in a room, the largest
block of empty tiles on a map, or the largest all-one rectangle in a binary
image. It is also called the maximal rectangle problem, and it reduces to the
largest rectangle under a histogram, row by row.

Write `maximal_rectangle(grid)` for the Miri programming language, a statically
typed, natively compiled programming language with first-class GPU
programming. It takes the grid as a list of rows of booleans, and returns the
largest rectangle of true cells as a `GridRectangle` with fields `top` and
`bottom`, the rows it covers, `left` and `right`, the columns it covers, and
`area`, the number of cells. The bounds are half-open: `top` is the first row
and `bottom` the first row after it, and likewise for the columns. The grid
`[[true, false, true, false, false], [true, false, true, true, true], [true,
true, true, true, true], [true, false, false, true, false]]` gives the rectangle
with rows 1 and 2, columns 2 to 4, and area 6.

The method works one row at a time. Each column's height is the number of true
cells in an unbroken run that ends in the current row. Under that histogram, the
largest rectangle whose bottom edge is this row is the largest rectangle under
the histogram, found by a stack in linear time, as in the largest rectangle in a
histogram. The best of those answers over all rows is the answer for the grid.

When several rectangles share the largest area, the one with the smallest
bottom bound is returned; among those, the one that ends first, and then the
one that starts first. A grid with no true cell, and an empty grid, have no
rectangle, and the function returns `None`. Rows that do not all have the same
length are not a grid: the program stops. The grid is not changed.

The method takes O(m × n) time for an m-by-n grid, since each row costs O(n),
and O(n) extra space for the heights and the stack.

---

Solution: [`maximal_rectangle.mi`](maximal_rectangle.mi) · Tests: [`maximal_rectangle_test.mi`](maximal_rectangle_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
