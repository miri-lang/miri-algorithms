# Fibonacci search in Miri

Write `fibonacci_search(items, target)` over a list that is already in
ascending order. It returns the index of an element equal to `target`, or
`None` when the list does not hold it. When `target` occurs more than once,
the index of any one of its copies is a correct answer.

Like a binary search it narrows a window around the target, but it splits the
window at Fibonacci numbers instead of halving it: a window of F(k) positions
is probed at F(k - 2) from its start, leaving F(k - 2) positions before the
probe and F(k - 1) after it. The search starts from the smallest Fibonacci
number not less than the list's length, treating positions past the end as
holding values larger than any element, and computes its probes with addition
and subtraction only.

The function works for any element type that can be compared. An empty list
holds nothing. It makes O(log n) comparisons, uses constant extra space, and
leaves the list passed in as it was.

---

Solution: [`fibonacci_search.mi`](fibonacci_search.mi) · Tests: [`fibonacci_search_test.mi`](fibonacci_search_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
