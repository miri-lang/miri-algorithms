# Pairing heap in Miri

A pairing heap is a min-heap in which a node may have any number of child
heaps, and every operation is built from one cheap merge. Write it as a
persistent value: a recursive enum `PairingHeap<T>` with two variants, `Empty`,
and `Node(item, children)` holding the smallest element of its subtree and the
heaps below it.

No operation changes a heap. Each one returns a new heap, and the new heap
shares every subtree it does not change with the heaps it was built from.

Write these functions over `PairingHeap<T>`:

- `merge(first, second)` returns a heap holding the elements of both. It takes
  constant time: the heap with the larger root becomes a new child of the
  other.
- `insert(heap, item)` returns the heap with `item` added. Duplicates are kept.
- `peek(heap)` returns the smallest element, or `None` for the empty heap.
- `pop(heap)` returns the smallest element together with the heap of the other
  elements, as `(item, rest)`, or `None` for the empty heap. Popping merges the
  children in two passes: neighbours are merged in pairs from the left, then
  the pairs are merged together from the right. Both passes take time
  proportional to the number of children; the amortized cost of a pop is
  O(log n).
- `from_list(items)` returns a heap holding every element of a list.

Any ordered element type works. Popping every element yields them in ascending
order.

---

Solution: [`pairing_heap.mi`](pairing_heap.mi) · Tests: [`pairing_heap_test.mi`](pairing_heap_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
