# Intersection of two sorted lists in Miri

Write a function that returns the elements two sorted lists have in common.

`intersection_of_sorted_lists(first, second)` takes two lists in ascending
order and returns their common elements in ascending order. Duplicates are
counted, as in a multiset intersection: a value that appears twice in one list
and three times in the other appears twice in the result. Lists with nothing
in common, or an empty list, give an empty list. It works for any element type
that can be compared, and leaves the lists passed in as they were.

The cost is O(m + n) time for lists of m and n elements; the lists are not
searched or hashed, only walked once.

---

Solution: [`intersection_of_sorted_lists.mi`](intersection_of_sorted_lists.mi) · Tests: [`intersection_of_sorted_lists_test.mi`](intersection_of_sorted_lists_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
