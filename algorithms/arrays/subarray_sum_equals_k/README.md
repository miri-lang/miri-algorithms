# Subarray sum equals k in Miri

Write `count_subarrays_with_sum(items, target)`, which returns how many
contiguous runs of a list of integers add up to `target`. The task is also
called counting subarrays with a given sum; the linear-time solution keeps
the prefix sums seen so far in a map.

Every non-empty run counts, so runs that overlap, and runs that hold the same
values at different positions, are counted separately. The list may hold
negative numbers and zeros, so a run's sum can fall and rise again; the
target may be zero or negative. An empty list has no runs.

The count takes one pass: O(n) time on average, and O(n) space for the map.
The list passed in is left as it was.

---

Solution: [`subarray_sum_equals_k.mi`](subarray_sum_equals_k.mi) · Tests: [`subarray_sum_equals_k_test.mi`](subarray_sum_equals_k_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
