# Bottom-up merge sort in Miri

Write `bottom_up_merge_sort(items)`, which returns the elements of a list in
ascending order using bottom-up merge sort, also called iterative merge sort.
It starts with runs of one element each and merges neighbouring runs in
passes: each pass merges every pair of runs into one run twice as wide, and
the passes repeat until a single run spans the whole list. The pass is the
helper `merge_pass(items, width)`, which returns the list after one pass in
which runs of `width` elements are merged in pairs. A run at the end of a pass
may be shorter than `width`, or have no partner.

- It works for any element type that can be compared with `<`: numbers,
  strings, and types that define their own ordering.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- The sort is stable: when two elements compare equal, the one that came first
  in the input comes first in the output.
- The running time is O(n log n) whatever the input order. There is no
  recursion, so the call stack does not grow with the length of the list.
- An empty list and a single-element list are returned unchanged.

---

Solution: [`bottom_up_merge_sort.mi`](bottom_up_merge_sort.mi) · Tests: [`bottom_up_merge_sort_test.mi`](bottom_up_merge_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
