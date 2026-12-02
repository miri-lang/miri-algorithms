# Binary heap in Miri

Write `MinHeap<T>`, a priority queue backed by a binary min-heap stored in a
list. It works for any element type that can be compared.

- `push(item)` adds an element in O(log n).
- `pop()` removes and returns the smallest element in O(log n), or `None`
  when the heap is empty.
- `peek()` returns the smallest element without removing it, in O(1), or
  `None` when the heap is empty.
- `length()` and `is_empty()` report how many elements are held.

Equal elements are all kept; popping until the heap is empty yields the
elements in ascending order.

---

Solution: [`binary_heap.mi`](binary_heap.mi) · Tests: [`binary_heap_test.mi`](binary_heap_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
