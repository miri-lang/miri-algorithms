# Search in a sorted matrix in Miri

Write `search_sorted_matrix(matrix, target)` for a matrix, given as a list of
rows, in which every row and every column is in ascending order. It returns
the position of an element equal to `target` as a `(row, column)` pair, or
`None` when the matrix does not hold it. Use the staircase walk: start at the
top-right corner and, at each step, rule out the current column when its
element is larger than the target, or the current row when it is smaller.

- Every row has the same length; the matrix may be square, wide or tall.
- A matrix with no rows, or with rows that hold nothing, holds nothing.
- When the target occurs more than once, any one of its positions may be
  returned.
- It works for any element type that can be compared, such as integers or
  strings.
- The matrix passed in is left as it was.

The cost is O(rows + columns) comparisons and constant extra space.

---

Solution: [`search_sorted_matrix.mi`](search_sorted_matrix.mi) · Tests: [`search_sorted_matrix_test.mi`](search_sorted_matrix_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
