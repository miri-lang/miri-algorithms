# Leftist heap in Miri

A leftist heap, also called a leftist tree, is a min-heap built from binary
trees that stay shallow on their right side. Write it as a persistent value: a
recursive enum `LeftistHeap<T>` with two variants, `Empty`, and `Node(rank,
item, left, right)`, where `rank` is the length of the path from the node down
through right children only. Every node keeps its left child's rank at least
as large as its right child's, so the rank of a node is one more than the rank
of its right child.

No operation changes a heap. Each one returns a new heap, and the new heap
shares every subtree it does not change with the heaps it was built from.

Write these functions over `LeftistHeap<T>`:

- `merge(first, second)` returns a heap holding the elements of both. It takes
  time proportional to the sum of the lengths of the two right spines, which
  is O(log n).
- `insert(heap, item)` returns the heap with `item` added. Duplicates are kept.
- `peek(heap)` returns the smallest element, or `None` for the empty heap.
- `pop(heap)` returns the smallest element together with the heap of the other
  elements, as `(item, rest)`, or `None` for the empty heap.
- `from_list(items)` returns a heap holding every element of a list.

Elements are compared with `<=`, so the heap works for any ordered type.
Popping every element of a heap yields its elements in ascending order, so a
heap sorts a list by inserting it and then popping until the heap is empty.

---

Solution: [`leftist_heap.mi`](leftist_heap.mi) · Tests: [`leftist_heap_test.mi`](leftist_heap_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
