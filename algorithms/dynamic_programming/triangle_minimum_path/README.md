# Triangle minimum path in Miri

Write two functions over a triangle of integers, given as a list of rows in
which row i holds i + 1 entries. A path starts at the apex, the single entry
of row 0, and from entry j of a row steps to entry j or entry j + 1 of the
next row, ending in the bottom row; its sum is the total of the entries it
visits. The problem is also called the minimum path sum in a triangle.

- `minimum_triangle_path_sum(triangle)` returns the smallest sum of any
  path, or `None` when the triangle has no row.
- `minimum_triangle_path(triangle)` returns a cheapest path itself, as the
  position of the entry it takes in each row, from the apex down; it starts
  with 0. When the two entries below are as cheap as each other, the path
  continues at the same position. A triangle with no row gives an empty list.

Entries may be zero or negative. Every partial sum along a path must fit in
an `int`. Work bottom-up in O(n^2) time for n rows; the sum alone must use
O(n) extra space, one row of the table, while the path may keep one choice
per entry. The triangle passed in is left as it was.

---

Solution: [`triangle_minimum_path.mi`](triangle_minimum_path.mi) · Tests: [`triangle_minimum_path_test.mi`](triangle_minimum_path_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
