# Subsets in Miri

Write `subsets(items)`, which returns every subset of a list: its power set,
all 2^n ways to select some of its n items.

- Return each subset as a list that keeps the selected items in the order
  they appear in `items`.
- Return the subsets in lexicographic order of the positions they hold, a
  subset coming before every subset that extends it. The empty subset is
  first; for `[a, b, c]` the result is `[]`, `[a]`, `[a, b]`, `[a, b, c]`,
  `[a, c]`, `[b]`, `[b, c]`, `[c]`.
- Items are selected by position, so equal items are not merged: `[7, 7]` has
  four subsets, `[]`, `[7]`, `[7, 7]` and `[7]`.
- The empty list has one subset, the empty list.
- Work for any element type, and leave the caller's list unchanged.
- Build the subsets by backtracking: O(n) work per subset.

---

Solution: [`subsets.mi`](subsets.mi) · Tests: [`subsets_test.mi`](subsets_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
