# Patience sort in Miri

Patience sort, named after the solitaire game it resembles, sorts by dealing
the elements onto piles and then merging the piles. Write `patience_sort(items)`,
which returns the elements of a list in ascending order using it, and its two
helpers: `deal(items)`, which returns the piles, and `merge_piles(piles)`,
which merges them into one ascending list.

- `deal` places each element on the leftmost pile whose top is greater than
  it, or on a new pile at the right when there is none. Each pile is returned
  from its bottom element to its top, and reads strictly descending: equal
  elements never share a pile. An empty list gives no piles.
- The number of piles `deal` returns is the length of the longest
  non-decreasing subsequence of the input.
- `merge_piles` repeatedly takes the smallest top among the piles, with a
  min-heap of the tops. Where two tops are equal, the one on the pile dealt
  first is taken first.
- It works for any element type that can be compared with `<` and `>`:
  numbers, strings, and types that define their own ordering.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- The sort is stable: elements that compare equal keep their relative order.
- The running time is O(n log n) whatever the input order.
- An empty list and a single-element list are returned unchanged.

---

Solution: [`patience_sort.mi`](patience_sort.mi) · Tests: [`patience_sort_test.mi`](patience_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
