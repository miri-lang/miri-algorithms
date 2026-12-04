# Upper bound in Miri

Write `upper_bound(items, target)` over a list that is already in ascending
order. It returns the first index whose element is greater than `target`, or
the list's length when no element is. That is the position at which `target`
could be inserted after every element equal to it while keeping the list
sorted; together with a lower bound it gives the range of a value's copies.

The function works for any element type that can be compared. An empty list
gives zero. It makes O(log n) comparisons, uses constant extra space, and
computes its midpoint without overflowing on a very long list. The list passed
in is left as it was.

---

Solution: [`upper_bound.mi`](upper_bound.mi) · Tests: [`upper_bound_test.mi`](upper_bound_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
