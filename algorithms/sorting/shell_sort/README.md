# Shell sort in Miri

Write `shell_sort(items)`, which returns the elements of a list in ascending
order using Shell's method: insertion sort over elements that are a fixed gap
apart, repeated for a shrinking sequence of gaps, with the final pass at gap 1.

The gaps are Ciura's sequence, 1, 4, 10, 23, 57, 132, 301, 701. For a list
longer than 701, each further gap is 2.25 times the one before it, rounded
down, for as long as the next gap is still shorter than the list. The passes
run from the largest gap to the smallest.

- It works for any element type that can be compared with `<` and `>`:
  numbers, strings, and types that define their own ordering.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- The sort is not stable: an element can jump over an equal one, so equal
  elements may change their relative order.
- The worst case is O(n^2). The gap sequence has no proven bound below that,
  and on typical input the sort does far fewer comparisons than insertion sort.
- An empty list and a single-element list are returned unchanged.

---

Solution: [`shell_sort.mi`](shell_sort.mi) · Tests: [`shell_sort_test.mi`](shell_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
