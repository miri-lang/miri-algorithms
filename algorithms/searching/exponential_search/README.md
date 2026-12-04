# Exponential search in Miri

Write `exponential_search(items, target)` over a list that is already in
ascending order, also called galloping or doubling search. It returns the
index of the first element equal to `target`, or `None` when the list does
not hold it.

Instead of halving the whole list from the start, the search first probes
positions 1, 2, 4, 8 and so on, doubling each time, until it reaches an element
that is not less than `target` or passes the end. The answer then lies between
the last two positions probed, and a binary search over that stretch finds it.

The function works for any element type that can be compared. An empty list
holds nothing, and duplicates resolve to the first occurrence. It makes
O(log i) comparisons, where i is the position of the first element not less
than `target`, so an answer near the front is found quickly in a list of any
length. It uses constant extra space, and the list passed in is left as it
was.

---

Solution: [`exponential_search.mi`](exponential_search.mi) · Tests: [`exponential_search_test.mi`](exponential_search_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
