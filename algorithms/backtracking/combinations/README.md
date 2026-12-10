# Combinations in Miri

Write `combinations(items, k)`, which returns every way to choose `k` of the
given items when order does not matter: the k-combinations of n items, also
called "n choose k".

- Return each combination as a list that keeps the chosen items in the order
  they appear in `items`.
- Return the combinations in lexicographic order of the positions chosen: for
  `[a, b, c, d]` and k = 2, `[a, b]`, `[a, c]`, `[a, d]`, `[b, c]`, `[b, d]`,
  `[c, d]`.
- Items are chosen by position, so equal items are not merged: two of
  `[1, 1, 2]` are `[1, 1]`, `[1, 2]` and `[1, 2]`.
- Choosing zero items gives one combination, the empty list, even from an
  empty list. A `k` below zero or above the number of items gives none.
- Work for any element type, and leave the caller's list unchanged.
- Build the combinations by backtracking, abandoning a partial choice as soon
  as too few items remain to complete it: O(k) work per combination.

---

Solution: [`combinations.mi`](combinations.mi) · Tests: [`combinations_test.mi`](combinations_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
