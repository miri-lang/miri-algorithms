# D-ary heap in Miri

Write `DAryHeap<T>`, a min-heap in which every node has up to d children
instead of two, stored level by level in a list. It works for any element type
that can be compared. Also called a d-heap; with d = 2 it is the ordinary
binary heap.

- `DAryHeap<T>(arity)` creates an empty heap whose nodes have up to `arity`
  children. An `arity` below 2 stops the program.
- `push(item)` adds an element in O(log n / log d).
- `pop()` removes and returns the smallest element in O(d log n / log d), or
  `None` when the heap is empty.
- `peek()` returns the smallest element without removing it, in O(1), or
  `None` when the heap is empty.
- `length()` and `is_empty()` report how many elements are held.

Equal elements are all kept; popping until the heap is empty yields the
elements in ascending order, whatever the arity.

---

Solution: [`d_ary_heap.mi`](d_ary_heap.mi) · Tests: [`d_ary_heap_test.mi`](d_ary_heap_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
