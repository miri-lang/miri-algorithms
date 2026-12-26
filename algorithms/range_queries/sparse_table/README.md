# Range minimum query with a sparse table in Miri

Write `SparseTable<T>`, which answers the smallest element of any range of a
list in constant time. The table is built once, in O(n log n) time, from the
list. It is called a sparse table because it stores only the windows of 1, 2,
4, ... elements that start at each position, and each query combines two of
them. The problem it solves is called range minimum query.

- `SparseTable<T>(items)` builds the table over `items`. The element type `T`
  may be any type whose values can be compared with `<`, such as integers or
  strings. The list passed in is left as it was.
- `range_minimum(low, high)` returns the smallest element from index `low` up
  to, but not including, `high`, in O(1) time. It returns `None` when the range
  is empty, or when it does not lie inside the list: `low` must be at least 0,
  and `high` at most the length.

When the smallest element occurs more than once, its value is the same
whichever copy is found. The list may be empty, and may hold negative numbers.

---

Solution: [`sparse_table.mi`](sparse_table.mi) · Tests: [`sparse_table_test.mi`](sparse_table_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
