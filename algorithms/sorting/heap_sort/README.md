# Heapsort in Miri

Heapsort, also called heap sort, sorts a list by building a max-heap inside
it and then taking the largest element off the heap one at a time.

Write `heap_sort(items)`, which returns the elements of a list in ascending
order using heapsort.

- The heap lives inside the list: the children of the element at index `i`
  sit at `2i + 1` and `2i + 2`, and no child is larger than its parent. No
  separate heap structure is needed.
- It works for any element type that can be compared with `<` and `>`:
  numbers, strings, and so on.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- The sort takes O(n log n) comparisons in every case, and it needs no extra
  storage beyond the returned list.
- The sort is not stable: elements that compare equal may leave their
  original order.
- An empty list and a single-element list are returned unchanged.

---

Solution: [`heap_sort.mi`](heap_sort.mi) · Tests: [`heap_sort_test.mi`](heap_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
