# Sorted list in Miri

Write `SortedList<T>`, a list that keeps its elements in ascending order at
all times, finding each element's place by binary search. It works for any
element type that can be compared.

- `insert(item)` adds an element in its place in the order: O(log n)
  comparisons, though the elements after it move by one place.
- `remove(item)` removes one element equal to `item` and returns `true`, or
  returns `false` and changes nothing when no element is equal to it.
- `contains(item)` returns whether an element equal to `item` is held, in
  O(log n).
- `index_of(item)` returns the position of the first element equal to
  `item`, in O(log n), or `None` when there is none.
- `get(index)` returns the element at a position in ascending order, in
  O(1); a position below 0 or not below the length stops the program.
- `first()` and `last()` return the smallest and the largest element, or
  `None` when the list is empty.
- `items()` returns the elements in ascending order as a list; changing that
  list does not change the sorted list.
- `length()` and `is_empty()` report how many elements are held.

Equal elements are all kept, side by side.

---

Solution: [`sorted_list.mi`](sorted_list.mi) · Tests: [`sorted_list_test.mi`](sorted_list_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
