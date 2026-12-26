# Spiral order of a matrix in Miri

The spiral order of a matrix is the order in which a walk around its edge,
turning clockwise, visits every element: along the top row, down the right
column, back along the bottom row, up the left column, then inwards around the
ring that is left, until nothing remains. It is also called spiral traversal
or spiral matrix order.

Write `spiral_order(matrix)` for the Miri programming language, a statically
typed, natively compiled programming language with first-class GPU
programming. It takes a matrix as a list of rows, of any element type, and
returns a list of its elements in spiral order, starting at the top-left
corner. The matrix may be non-square: a single row is read from left to right,
and a single column from top to bottom. The matrix `[[1, 2, 3], [4, 5, 6],
[7, 8, 9]]` gives `[1, 2, 3, 6, 9, 8, 7, 4, 5]`.

An empty matrix, and a matrix whose rows are all empty, gives an empty list.
Rows that do not all have the same length are not a matrix: the program stops.
The matrix is not changed, and every element appears in the result once.

The walk reads each element once, so it takes O(m × n) time for an m-by-n
matrix, and the result takes O(m × n) space.

---

Solution: [`spiral_order.mi`](spiral_order.mi) · Tests: [`spiral_order_test.mi`](spiral_order_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
