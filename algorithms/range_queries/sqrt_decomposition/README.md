# Sqrt decomposition in Miri

Also called block decomposition or the square-root decomposition of an array.
Write `SqrtDecomposition`, a list of integers that answers the sum and the
smallest element of any range and accepts changes to single elements. The
list is cut into blocks of about the square root of its length, and each block
keeps its sum and its smallest element.

- `SqrtDecomposition(items)` builds the structure over `items` in O(n).
  Writing to the structure never changes `items`.
- `length()` returns the number of elements.
- `set(index, value)` replaces the element at `index` in O(sqrt n). It stops
  the program when `index` is not below the length.
- `range_sum(low, high)` returns the sum of the elements at positions `low` up
  to, not including, `high`, in O(sqrt n). An empty range sums to zero.
- `range_minimum(low, high)` returns the smallest of those elements in
  O(sqrt n), or `None` when the range is empty.

Both range queries return `None` when the range does not lie within the list:
`low` must be at least zero, `high` at most the length, and `low` no greater
than `high`. Positions count from zero.

---

Solution: [`sqrt_decomposition.mi`](sqrt_decomposition.mi) · Tests: [`sqrt_decomposition_test.mi`](sqrt_decomposition_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
