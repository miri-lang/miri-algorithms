# Sliding window maximum in Miri

Write `sliding_window_maximum(items, width)`, which slides a window of
`width` consecutive elements along a list, one position at a time, and
returns the largest element of the window at each position, from the window
at the front of the list to the one at the back. The problem is also known
as the maximum of all subarrays of size k.

A list of n elements has `n - width + 1` windows, so the result holds that
many values; it is empty when `width` is larger than the list, and when the
list is empty. `width` must be at least one. The function works for any
element type that can be compared, and it must run in O(n) time, whatever the
width: looking at every element of every window, O(n * width), is too slow.
The list passed in is left as it was.

---

Solution: [`sliding_window_maximum.mi`](sliding_window_maximum.mi) · Tests: [`sliding_window_maximum_test.mi`](sliding_window_maximum_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
