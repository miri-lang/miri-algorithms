# Fibonacci heap in Miri

Write `FibonacciHeap<T>`, a priority queue that returns its least key first and
can lower a key in place. Also called a Fibonacci queue. Keys are any type that
can be compared with `<` and `>`. A Fibonacci heap lowers a key
without a search and merges two heaps cheaply.

- `insert(key)` adds a key and returns a handle to its node. The handle is how
  the caller refers to that key later.
- `minimum()` returns the least key, or `None` when the heap is empty. It does
  not remove the key.
- `extract_min()` removes the least key and returns it, or returns `None` when
  the heap is empty. Among equal least keys, which one goes is not specified.
- `decrease_key(handle, key)` lowers the key the handle names to `key` and
  answers `true`. It answers `false` and changes nothing when the handle is
  stale, meaning its key has already been removed. It stops the program when
  `key` is greater than the key the handle holds.
- `delete(handle)` removes the key the handle names and returns it, or returns
  `None` when the handle is stale.
- `merge(other)` adds every key of `other` to this heap. `other` is left as it
  was.
- `length()` returns the number of keys. `keys()` returns every key in no
  particular order.
- `is_valid()` answers whether the heap obeys its rules: each child is not less
  than its parent, the least key is a root's, and each node's count of children
  is right.

Insert, minimum and decrease-key take O(1) amortised time, extract-min and
delete take O(log n) amortised, and merge takes time proportional to the number
of keys in the other heap.

The heap is a set of heap-ordered trees whose roots and siblings are joined in
circular doubly linked lists. Extract-min links roots of equal degree together,
and decrease-key cuts a node loose from its parent, cutting the parent as well
when it has already lost a child. These two rules keep the trees shallow enough
for the bounds above.

---

Solution: [`fibonacci_heap.mi`](fibonacci_heap.mi) · Tests: [`fibonacci_heap_test.mi`](fibonacci_heap_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
