# Two sum in Miri

Write `two_sum(items, target)`: given a list of integers in any order and a
target, return the indices `(first, second)`, with `first < second`, of two
elements that add up to the target, or `None` when no two elements do. The
problem is also known as the pair-sum problem on an unsorted list.

An element may not be paired with itself, but two equal elements at
different indices may form a pair. When several pairs qualify, return the one
whose second index is smallest, and among those the one whose first index is
smallest. An empty list or a list of one element has no pair.

The solution makes one pass over the list, in O(n) time on average, using
O(n) extra space. The list passed in is left as it was.

---

Solution: [`two_sum.mi`](two_sum.mi) · Tests: [`two_sum_test.mi`](two_sum_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
