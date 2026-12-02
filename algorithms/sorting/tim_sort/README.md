# Timsort in Miri

Write `tim_sort(items)`, which returns the elements of a list in ascending
order using Timsort, the hybrid sort that Tim Peters designed. It combines
merge sort with insertion sort, and is also called tim sort. The list is
divided into natural runs. Short runs are lengthened by insertion, merged
pairwise by a stack that keeps the run lengths balanced, and merged to one
sorted list at the end.

Write these parts with the sort:

- `minimum_run_length(length)`: the shortest run worth keeping for a list of
  `length` elements. A length below 64 is its own minimum. For a longer list,
  halve the length while it is 64 or more, remembering whether any halved-off
  bit was 1; the minimum is the length left, plus one if a bit was remembered.
  The result is between 32 and 64.
- Natural runs: starting at an index, take the ascending stretch that runs from
  there (each element not smaller than the one before). A strictly descending
  stretch (each element smaller than the one before) is reversed instead, which
  keeps the sort stable because such a stretch holds no equal elements.
- Extension: a natural run shorter than the minimum run length takes the
  following elements, up to the minimum or the end of the list. Each is placed
  into the run by binary insertion: a binary search for the position after
  every element not greater than it.
- The run stack: each finished run is pushed on a stack. After each push, the
  top runs are merged while they break the invariants: each run is longer than
  the two runs above it together, and the run above is longer than the top run.
  At the end the stack is merged down to one run.
- `merge(left, right)` merges two sorted lists. A tie takes from `left`, which
  holds the earlier elements.

This sort does not use galloping mode, the search for runs of one list inside
another that a full Timsort uses to speed up merges of runs of very different
lengths. Every merge is a plain two-way merge.

- It works for any element type that can be compared with `<`.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- The sort is stable: when two elements compare equal, the one that came first
  in the input comes first in the output.
- The running time is O(n log n) in every case. An input that is one ascending
  run, or one strictly descending run, costs O(n).
- An empty list and a single-element list are returned unchanged.

---

Solution: [`tim_sort.mi`](tim_sort.mi) · Tests: [`tim_sort_test.mi`](tim_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
