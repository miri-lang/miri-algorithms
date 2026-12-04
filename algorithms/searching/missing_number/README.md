# Missing number in Miri

Write `missing_number(items)`. The list `items` holds n distinct integers
taken from the n + 1 numbers 0, 1, …, n, in any order, so exactly one number
of that range is absent. Return it.

An empty list is missing 0. The missing number may be 0, n or anything
between. The caller guarantees the shape of the input; a list that is not of
this shape need not give a meaningful answer.

The function makes one pass, O(n), with constant extra space, and must not
overflow for any list that fits in memory: summing the list and subtracting
from n(n + 1) / 2 is not enough. The list passed in is left as it was.

---

Solution: [`missing_number.mi`](missing_number.mi) · Tests: [`missing_number_test.mi`](missing_number_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
