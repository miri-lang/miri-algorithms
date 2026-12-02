# Pancake sort in Miri

Pancake sort sorts a stack of pancakes using one tool: a spatula that flips the
top few pancakes over. Write `pancake_sort(items)`, which returns the elements
of a list in ascending order using only prefix flips, together with the flips
it made.

- A flip of length `k` reverses the first `k` elements of the list and leaves
  the rest alone.
- `pancake_sort` returns a `PancakeSortResult`, a struct with the field
  `sorted` holding the sorted list and the field `flips` holding the lengths of
  the flips, as a list of integers, in the order they were made.
- Replaying the flips on the input, each one reversing the prefix of the length
  it names, gives the sorted list. Every flip in the list has length 2 or more.
- It works for any element type that can be compared with `<` and `>`:
  numbers, strings, and types that define their own ordering.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- The sort is not stable: equal elements may trade places.
- At most two flips are made per element, and the running time is O(n^2)
  comparisons. A list that is already sorted needs no flips.
- An empty list and a single-element list are returned unchanged, with no
  flips.

---

Solution: [`pancake_sort.mi`](pancake_sort.mi) · Tests: [`pancake_sort_test.mi`](pancake_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
