# Binary search in Miri

Write two functions over a list that is already in ascending order:

- `lower_bound(items, target)` returns the first index whose element is not
  less than `target`, or the list's length when every element is smaller. It
  is the position at which `target` could be inserted to keep the list sorted.
- `binary_search(items, target)` returns the index of the first element equal
  to `target`, or `None` when the list does not hold it.

Both work for any element type that can be compared, and both make O(log n)
comparisons. The midpoint must be computed without overflowing on a very long
list.

---

Solution: [`binary_search.mi`](binary_search.mi) · Tests: [`binary_search_test.mi`](binary_search_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
