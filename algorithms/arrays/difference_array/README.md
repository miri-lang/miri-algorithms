# Difference array in Miri

Write a type `DifferenceArray` that holds a list of integers and takes
updates that add an amount to a whole range of it in constant time, by
storing the differences between neighbouring values instead of the values
(the technique is also called a difference table, the inverse of prefix
sums).

- `DifferenceArray(items)` starts from the values in `items`.
- `add(start, end, amount)` adds `amount` to every value from index `start`
  up to, but not including, index `end`. An empty range (`start == end`)
  changes nothing. A range that does not lie within the list, with `start`
  below zero, `end` past the length, or `start` greater than `end`, is an
  error that stops the program.
- `values()` returns the values with every update applied.
- `length()` returns the number of values.

Each update takes O(1) time; reading the values back takes O(n). The list
passed in is left as it was.

---

Solution: [`difference_array.mi`](difference_array.mi) · Tests: [`difference_array_test.mi`](difference_array_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
