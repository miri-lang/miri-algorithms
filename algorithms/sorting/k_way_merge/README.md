# K-way merge sort in Miri

K-way merge sort sorts a list by splitting it into runs, sorting each run, and
then merging all the sorted runs in one pass. It is the pattern behind external
sorting, where the runs are too large for memory and the merge reads them
together. Write `k_way_merge_sort(items, run_length)`, which returns the
elements of a list in ascending order: it cuts the list into runs of
`run_length` elements, sorts each run with insertion sort, and merges the k
sorted runs at once through a min-heap that holds one cursor per run.

- The last run may be shorter than `run_length` when the length of the list is
  not a multiple of it. A list shorter than one run is sorted as a single run.
- `run_length` must be at least 1. Any smaller value, zero or negative, is an
  error.
- It works for any element type that can be compared with `<`: numbers,
  strings, and types that define their own ordering.
- The sort is stable: when two elements compare equal, the one that came first
  in the input comes first in the output.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- The running time is O(n · r) for the insertion sorts, with runs of `r`
  elements, plus O(n log k) for the merge of the k = n / r runs.
- An empty list is returned unchanged.

---

Solution: [`k_way_merge.mi`](k_way_merge.mi) · Tests: [`k_way_merge_test.mi`](k_way_merge_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
