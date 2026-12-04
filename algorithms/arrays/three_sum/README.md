# Three sum in Miri

Write `three_sum(items)`: given a list of integers in any order, return every
distinct triple of elements, taken at three different positions, that adds
up to zero. The problem is also called 3SUM.

Return each triple as `(a, b, c)` with `a <= b <= c`, and return the triples
in ascending order of `a`, then of `b`. A triple appears once, however many
ways the list can form it: `[-1, -1, 0, 1, 1]` gives only `(-1, 0, 1)`. A
value may be used only as often as it occurs in the list. A list with no such
triple, including any list of fewer than three elements, gives an empty list.

The solution takes O(n^2) time and O(n) extra space beyond the triples it
returns. The list passed in is left as it was.

---

Solution: [`three_sum.mi`](three_sum.mi) · Tests: [`three_sum_test.mi`](three_sum_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
