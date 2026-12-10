# Subset sum search in Miri

Write `subset_sum_search(items, target)`, which finds every subset of a list
of numbers whose sum is a target, by a backtracking search that abandons a
branch as soon as it cannot succeed. Where the subset sum problem asks only
whether such a subset exists, this search lists every one of them.

- A subset is a choice of positions in `items`, so equal numbers at
  different positions make different subsets: `[1, 1]` reaches 1 twice.
  Each subset lists its numbers in the order they appear in `items`.
- Return the subsets in lexicographic order of the positions they choose, a
  subset coming before every subset that extends it:
  `subset_sum_search([3, 34, 4, 12, 5, 2], 9)` is `[[3, 4, 2], [4, 5]]`.
- A target of zero is reached by the empty subset (and by any subset of
  zeros). An unreachable or negative target has no subset.
- No number may be negative; a negative number stops the program.
- Prune the search: skip a number that would carry the sum past the target,
  and abandon a branch when all the numbers still ahead could not lift the
  sum to the target. The worst case remains O(2^n) for n numbers.
- Leave the caller's list unchanged.

---

Solution: [`subset_sum_search.mi`](subset_sum_search.mi) · Tests: [`subset_sum_search_test.mi`](subset_sum_search_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
