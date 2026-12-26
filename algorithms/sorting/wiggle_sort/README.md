# Wiggle sort in Miri

Wiggle sort rearranges a list of integers into a zigzag, so that it rises and
falls. Write `wiggle_sort(items)`, which returns a rearrangement of the list with

    a[0] <= a[1] >= a[2] <= a[3] >= ...

and `strict_wiggle_sort(items)`, which returns a rearrangement with each
comparison strict,

    a[0] < a[1] > a[2] < a[3] > ...

or `None` when no rearrangement of the values can be strict.

- `wiggle_sort` works on any list, and allows equal neighbours. It makes one
  pass over the list and costs O(n) comparisons.
- `strict_wiggle_sort` sorts a copy of the list, places the smaller half at the
  even positions and the larger half at the odd ones, and checks the result. It
  costs O(n log n), for the sort. It returns `None` for lists that cannot be
  arranged strictly. Two equal values can make that impossible: `[1, 1]` has no
  strict arrangement, while `[1, 5, 1, 1, 6, 4]` has one, `[1, 6, 1, 5, 1, 4]`.
- The caller's list is left as it was; each arrangement comes back in a new
  list.
- An empty list and a single-element list are zigzags already.

---

Solution: [`wiggle_sort.mi`](wiggle_sort.mi) · Tests: [`wiggle_sort_test.mi`](wiggle_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
