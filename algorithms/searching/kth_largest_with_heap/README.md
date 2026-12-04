# K-th largest element with a heap in Miri

Write `kth_largest(items, k)`, which returns the k-th largest element of a
list in one pass, keeping only k elements at a time. Use a min-heap of at
most k elements: every element enters it, and whenever it holds more than k,
its smallest element is removed. The smallest element left in the heap is the
answer.

- `k` counts from one: `k` = 1 asks for the largest element and `k` = length
  for the smallest.
- Equal elements each count, so in `[5, 5, 4]` the second largest is 5.
- When `k` is less than one or greater than the length, including any `k`
  for an empty list, the answer is `None`.
- It works for any element type that can be compared.
- The heap is part of the solution, written beside it; it supports adding an
  element, removing the smallest, and reading the smallest.
- The list passed in is left as it was.

The cost is O(n log k) time and O(k) extra space.

---

Solution: [`kth_largest_with_heap.mi`](kth_largest_with_heap.mi) · Tests: [`kth_largest_with_heap_test.mi`](kth_largest_with_heap_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
