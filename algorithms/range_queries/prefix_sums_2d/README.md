# Two-dimensional prefix sums in Miri

Write `GridPrefixSums`, which answers the sum of any rectangle of cells in a
grid of integers in constant time. The method is a table of prefix sums in two
dimensions, also called a summed-area table: a table built once from the grid
and then read four entries at a time.

- `GridPrefixSums(grid)` builds the table from `grid`, a list of rows, in
  O(rows * columns) time. The grid passed in is left as it was.
- `rectangle_sum(top, left, bottom, right)` returns the sum of the cells in
  rows `top` up to, but not including, `bottom`, and columns `left` up to, but
  not including, `right`, in O(1) time. Both ranges are half-open, so
  `rectangle_sum(0, 0, rows, columns)` sums the whole grid, and an empty
  rectangle sums to 0.

Every row of the grid must have the same length, and a ragged grid stops the
program. A grid with no rows, or with rows of no columns, is empty: only the
empty rectangle can be summed in it. A rectangle that does not lie inside the
grid, with `top` or `left` below zero, `bottom` past the number of rows,
`right` past the number of columns, or an end before its start, stops the
program. Cells may be zero or negative.

---

Solution: [`prefix_sums_2d.mi`](prefix_sums_2d.mi) · Tests: [`prefix_sums_2d_test.mi`](prefix_sums_2d_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
