# Interpolation search in Miri

Write `interpolation_search(items, target)` over a list of integers that is
already in ascending order. It returns the index of an element equal to
`target`, or `None` when the list does not hold it. When `target` occurs more
than once, the index of any one of its copies is a correct answer.

Rather than probing the middle of the remaining window, as a binary search
does, the search estimates where `target` would sit if the values rose evenly
between the two ends of the window, probes there, and keeps the side that can
still hold it.

An empty list holds nothing. A window whose ends hold the same value must not
cause a division by zero. The estimate must not overflow, even when the
values span the whole integer range. On evenly spread values the search makes
O(log log n) probes on average; it may make O(n) when the values grow very
unevenly. It uses constant extra space, and the list passed in is left as it
was.

---

Solution: [`interpolation_search.mi`](interpolation_search.mi) · Tests: [`interpolation_search_test.mi`](interpolation_search_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
