# Binomial heap in Miri

A binomial heap is a min-heap made of binomial trees: a tree of rank r holds
2^r elements, and a heap holds at most one tree of each rank. Because the
ranks are the bits of the element count, merging two heaps is like adding two
binary numbers, with a carry when two trees of the same rank meet. Write it as
a persistent value: a binomial tree is a struct `BinomialTree<T>` with a `root`
element and a list of `children`, and a heap is a list of trees kept in
ascending order of rank.

No operation changes a heap. Each one returns a new heap, and the new heap
shares every tree it does not change with the heaps it was built from.

Write these functions over heaps:

- `merge(first, second)` returns a heap holding the elements of both. Join the
  trees of equal rank by linking them: the tree with the larger root becomes a
  child of the other, which raises the rank by one.
- `insert(heap, item)` returns the heap with `item` added. Duplicates are kept.
- `peek(heap)` returns the smallest element, or `None` for the empty heap.
- `pop(heap)` returns the smallest element together with the heap of the other
  elements, as `(item, rest)`, or `None` for the empty heap. The tree holding
  the smallest root is removed, and its children are merged back in.
- `from_list(items)` returns a heap holding every element of a list.

A heap of n elements holds one tree for each bit set in n, so a heap of eight
elements is a single tree and a heap of seven holds three. Any ordered element
type works. Popping every element yields them in ascending order.

---

Solution: [`binomial_heap.mi`](binomial_heap.mi) · Tests: [`binomial_heap_test.mi`](binomial_heap_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
