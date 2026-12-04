# Longest increasing run in Miri

Write `longest_increasing_run(items)`, which finds the longest stretch of
consecutive elements in which each element is larger than the one before it,
also called the longest increasing contiguous subarray. Unlike the longest
increasing subsequence, the elements must be next to each other.

Return it as a `Run`, a struct of the index it starts at, `start`, and the
number of elements it holds, `length`.

- Equal neighbours break a run: the increase must be strict.
- When several runs share the greatest length, return the first.
- A single element is a run of length one; an empty list has only the empty
  run, `Run(0, 0)`.

It works for any element type that can be compared. It takes one pass, O(n)
time, and constant space. The list passed in is left as it was.

---

Solution: [`longest_increasing_run.mi`](longest_increasing_run.mi) · Tests: [`longest_increasing_run_test.mi`](longest_increasing_run_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
