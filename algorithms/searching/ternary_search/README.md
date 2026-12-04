# Ternary search in Miri

Write `ternary_search(low, high, objective)`, which finds where a unimodal
function reaches its maximum over the integers `low` to `high`, both
included. The function, `objective`, takes an integer and returns a value
that can be compared (an integer or a float, say); it is strictly increasing
up to its maximum and strictly decreasing after it, and either part may be
empty, so the maximum may sit at either end of the range.

Return the argument at which `objective` is largest, or `None` when the range
is empty (`low` greater than `high`). Do not evaluate the function at every
argument: the search must make O(log n) calls for a range of n integers, by
probing two points that split the range in thirds and discarding the third
that cannot hold the maximum.

---

Solution: [`ternary_search.mi`](ternary_search.mi) · Tests: [`ternary_search_test.mi`](ternary_search_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
