# Comb sort in Miri

Write `comb_sort(items)`, which returns the elements of a list in ascending
order using comb sort: bubble sort that compares elements a gap apart, starting
with a gap the size of the list and shrinking the gap by a factor of 1.3 after
each pass, until it reaches 1.

- It works for any element type that can be compared with `<` and `>`:
  numbers, strings, and types that define their own ordering.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- The sort is not stable: a swap across a gap can move an element past an equal
  one.
- The worst case is O(n^2) comparisons. A list that is already sorted still
  takes a few passes while the gap shrinks.
- An empty list and a single-element list are returned unchanged.

---

Solution: [`comb_sort.mi`](comb_sort.mi) · Tests: [`comb_sort_test.mi`](comb_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
