# Find the duplicate number in Miri

Write `find_duplicate(items)`. The list `items` holds n + 1 integers, each
between 1 and n inclusive, with n at least 1, so by the pigeonhole principle
some value occurs more than once. Exactly one distinct value repeats, though
it may occur any number of times. Return that value.

The list must not be changed, not even temporarily, and the function may use
only constant extra space: no copy, no sort, no set of seen values. It runs in
O(n) time. The caller guarantees the shape of the input; a list that does not
have it need not give a meaningful answer.

---

Solution: [`find_duplicate.mi`](find_duplicate.mi) · Tests: [`find_duplicate_test.mi`](find_duplicate_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
