# Natural merge sort in Miri

Write `natural_merge_sort(items)`, which returns the elements of a list in
ascending order using natural merge sort, also called run-based merge sort. It
first finds the natural runs of the list: the longest stretches already in
ascending order. A run goes on for as long as each element is not smaller than
the one before it, so equal elements stay together. Then it merges neighbouring
runs in passes, each pass halving the number of runs, until one run is left.
The helpers are `run_bounds(items)`, which returns where the runs start, and
`merge_pass(items, bounds)`, which merges each pair of neighbouring runs.

- It works for any element type that can be compared with `<`: numbers,
  strings, and types that define their own ordering.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- The sort is stable: when two elements compare equal, the one that came first
  in the input comes first in the output.
- Descending stretches are not reversed. A strictly descending list has a run
  of length one for each element, so it costs O(n log n), the same as any other
  unsorted input.
- An input that is already sorted is one run and costs O(n): one scan and no
  merges. In general the cost is O(n log r) for r natural runs.
- An empty list and a single-element list are returned unchanged.

---

Solution: [`natural_merge_sort.mi`](natural_merge_sort.mi) · Tests: [`natural_merge_sort_test.mi`](natural_merge_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
