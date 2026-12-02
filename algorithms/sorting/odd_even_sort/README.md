# Odd-even sort in Miri

Odd-even sort, also called brick sort, is a sorting method that only ever
swaps neighbours. Write `odd_even_sort(items)`, which returns the elements of
a list in ascending order using it.

Each round compares and swaps the pairs of neighbours that start at even
indices, then the pairs that start at odd indices. Rounds repeat until one
makes no swap, which means every neighbouring pair is in order.

- It works for any element type that can be compared with `<` and `>`:
  numbers, strings, and types that define their own ordering.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- A round that swaps nothing ends the sort, so a list that is already sorted
  costs a single round, O(n) comparisons. Otherwise it is O(n^2).
- The sort is stable: elements that compare equal keep their relative order.
- An empty list and a single-element list are returned unchanged.

---

Solution: [`odd_even_sort.mi`](odd_even_sort.mi) · Tests: [`odd_even_sort_test.mi`](odd_even_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
