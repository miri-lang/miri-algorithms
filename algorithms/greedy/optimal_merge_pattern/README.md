# Optimal merge pattern in Miri

Some sorted files are to be merged into one, two at a time. Merging two
files of sizes a and b produces one file of size a + b and costs a + b, the
number of records moved. The order of the merges changes the total cost:
merging 2, 3 and 4 costs 5 + 9 = 14 when 2 and 3 go first, but 7 + 9 = 16
when 3 and 4 do.

Write `optimal_merge_cost(sizes)`, returning the least total cost of merging
all the files whose sizes are listed in `sizes` into one.

- Every size is zero or more, and the sizes come in no particular order.
- No files, or a single file, need no merging: the cost is 0.
- Files of 20, 30, 10, 5 and 30 cost 205 to merge at best.
- The greedy rule finds the least cost: merge the two smallest files there
  are, add the result back as a file, and repeat. Keep the files in a
  min-heap so that the running time is O(n log n).
- The caller's list is left as it was.

---

Solution: [`optimal_merge_pattern.mi`](optimal_merge_pattern.mi) · Tests: [`optimal_merge_pattern_test.mi`](optimal_merge_pattern_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
