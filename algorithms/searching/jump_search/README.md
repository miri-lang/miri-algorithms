# Jump search in Miri

Write `jump_search(items, target)` over a list that is already in ascending
order, also called block search. It returns the index of the first element
equal to `target`, or `None` when the list does not hold it.

The search splits the list into blocks of about sqrt(n) elements. It jumps
from block to block, looking only at the last element of each, until it finds
a block whose last element is not less than `target`; it then scans that
block from its first element.

The function works for any element type that can be compared. An empty list
holds nothing, and duplicates resolve to the first occurrence, even when a run
of equal elements crosses a block boundary. It makes O(sqrt(n)) comparisons,
uses constant extra space, and leaves the list passed in as it was.

---

Solution: [`jump_search.mi`](jump_search.mi) · Tests: [`jump_search_test.mi`](jump_search_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
