# Merge two sorted lists in Miri

Write a function that merges two sorted lists into one sorted list, the
merge step of merge sort.

`merge_sorted_lists(first, second)` takes two lists in ascending order and
returns all of their elements together in ascending order. Duplicates, within
a list or across the two, are all kept. The merge is stable: equal elements
keep their order, and those of `first` come before those of `second`. When one
list is empty the result is the other; two empty lists give an empty list. It
works for any element type that can be compared, and leaves the lists passed
in as they were.

The cost is O(m + n) time for lists of m and n elements, and no more space
than the merged list.

---

Solution: [`merge_sorted_lists.mi`](merge_sorted_lists.mi) · Tests: [`merge_sorted_lists_test.mi`](merge_sorted_lists_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
