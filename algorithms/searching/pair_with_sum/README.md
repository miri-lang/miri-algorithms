# Pair with a given sum in Miri

Write `pair_with_sum(items, target)`, the two-pointer solution of the
two-sum problem on a sorted list. `items` is a list of integers in ascending
order; the function returns the indices `(left, right)`, with
`left < right`, of two elements whose sum is `target`, or `None` when no two
elements add up to it.

An element cannot pair with itself, but two equal elements at different
indices can pair with each other. An empty list and a single element have no
pair. When several pairs qualify, return the one with the smallest left
index, and for that left index the largest right index. Negative numbers and
zero are allowed.

The function makes one pass, O(n) for a list of n elements, with constant
extra space, and leaves the list passed in as it was.

---

Solution: [`pair_with_sum.mi`](pair_with_sum.mi) · Tests: [`pair_with_sum_test.mi`](pair_with_sum_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
