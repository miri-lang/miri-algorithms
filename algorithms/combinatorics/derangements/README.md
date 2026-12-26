# Derangements in Miri

A derangement is an arrangement of items in which no item stays where it
started; the number of them for n items, written !n, is the subfactorial
of n. Write `derangement_count(n)`, which returns !n, and
`derangements(items)`, which returns every derangement of a list.

- `derangement_count(n)` takes a count `n` that must not be negative. Compute
  it with the recurrence !n = (n - 1) * (!(n - 2) + !(n - 1)), starting from
  !0 = 1 and !1 = 0. It returns the count as an optional: `None` when it does
  not fit in an `int`. The largest count that fits is !20 = 895014631192902121,
  so `derangement_count(21)` is `None`.
- `derangements(items)` returns every arrangement of the list in which no
  item is at its original position, each as a list. Items are told apart by
  position, so equal items give repeated arrangements: `[7, 7]` has one
  derangement, `[7, 7]`, and `[1, 1, 2]` has two, `[1, 2, 1]` and `[2, 1, 1]`.
  The arrangements come in lexicographic order of the positions they take from
  the input: `[1, 2, 3]` gives `[2, 3, 1]` and then `[3, 1, 2]`.
- The empty list has one derangement, the empty list. A single item has none.
- Work for any element type, and leave the caller's list unchanged.
- Cost: O(n) steps for the count; O(n * n!) for the enumeration, and it lists
  exactly !n arrangements of n items.

---

Solution: [`derangements.mi`](derangements.mi) · Tests: [`derangements_test.mi`](derangements_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
