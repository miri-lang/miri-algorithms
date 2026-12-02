# Cocktail shaker sort in Miri

Write `cocktail_shaker_sort(items)`, which returns the elements of a list in
ascending order using cocktail shaker sort: bubble sort that alternates
direction, a forward pass that carries the largest unsorted element to the
right and a backward pass that carries the smallest to the left. Also called
cocktail sort, shaker sort or bidirectional bubble sort.

- It works for any element type that can be compared with `<` and `>`:
  numbers, strings, and types that define their own ordering.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- The sort is stable: elements that compare equal keep their relative order.
- The sort stops after a round, a forward pass and a backward pass, in which
  nothing was swapped. A list that is already sorted costs one such round, O(n).
  Otherwise the running time is O(n^2).
- An empty list and a single-element list are returned unchanged.

---

Solution: [`cocktail_shaker_sort.mi`](cocktail_shaker_sort.mi) · Tests: [`cocktail_shaker_sort_test.mi`](cocktail_shaker_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
