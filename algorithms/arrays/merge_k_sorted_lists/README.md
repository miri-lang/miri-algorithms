# Merge k sorted lists in Miri

Write a function that merges any number of sorted lists into one sorted list,
the k-way merge used by external sorting.

`merge_k_sorted_lists(lists)` takes a list of lists, each in ascending order,
and returns all of their elements together in ascending order. Duplicates are
all kept. The merge is stable: equal elements keep their order within a list,
and elements of an earlier list come before equal elements of a later one. An
empty list of lists, or one whose lists are all empty, gives an empty list.
It works for any element type that can be compared, and leaves the lists
passed in as they were.

With n elements in k lists, the cost is O(n log k) time, using a min-heap that
never holds more than one entry per list, and O(k) extra space beyond the
merged list. The heap is part of the solution.

---

Solution: [`merge_k_sorted_lists.mi`](merge_k_sorted_lists.mi) · Tests: [`merge_k_sorted_lists_test.mi`](merge_k_sorted_lists_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
