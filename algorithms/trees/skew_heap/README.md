# Skew heap in Miri

A skew heap, also called a self-adjusting heap, is a min-heap that needs no
balance information: every merge swaps the children it touches. Write it as a
persistent value: a recursive enum `SkewHeap<T>` with two variants, `Empty`,
and `Node(item, left, right)` holding the smallest element of its subtree and
its two child heaps.

No operation changes a heap. Each one returns a new heap, and the new heap
shares every subtree it does not change with the heaps it was built from.

Write these functions over `SkewHeap<T>`:

- `merge(first, second)` returns a heap holding the elements of both. Walk
  down the right edges of the two heaps, always keeping the smaller root on
  top. At each node on the way, the merged part becomes the left child and the
  old left child becomes the right child, every time, with no test for which
  side is longer.
- `insert(heap, item)` returns the heap with `item` added. Duplicates are kept.
- `peek(heap)` returns the smallest element, or `None` for the empty heap.
- `pop(heap)` returns the smallest element together with the heap of the other
  elements, as `(item, rest)`, or `None` for the empty heap.
- `from_list(items)` returns a heap holding every element of a list.

Any ordered element type works. Popping every element yields them in ascending
order. Insertions and pops take O(log n) amortized time, though a single merge
can take linear time; the amortized bound is the one to state.

---

Solution: [`skew_heap.mi`](skew_heap.mi) · Tests: [`skew_heap_test.mi`](skew_heap_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
