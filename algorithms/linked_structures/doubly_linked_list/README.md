# Doubly linked list in Miri

A doubly linked list, also called a two-way linked list, is a sequence in
which every element knows its neighbour on each side. The list can be walked
from either end, and an element can be unhooked from the middle without
searching for the one before it. Write `DoublyLinkedList<T>`, a list of values
of any type, with these operations:

- `DoublyLinkedList()` creates an empty list.
- `push_front(value)` and `push_back(value)` add an element at the first or
  last position and return the new element's handle.
- `pop_front()` and `pop_back()` remove the first or last element and return
  its value, or `None` when the list is empty.
- `insert_after(handle, value)` and `insert_before(handle, value)` add an
  element next to the element that `handle` names, and return the new
  element's handle, or `None` when `handle` is stale.
- `remove(handle)` removes the element that `handle` names and returns its
  value, or `None` when `handle` is stale.
- `get(handle)` returns the value of the element that `handle` names, or
  `None` when `handle` is stale. `set(handle, value)` replaces that value and
  answers `true`, or answers `false` and changes nothing when `handle` is
  stale.
- `front()` and `back()` return the handle of the first or last element, or
  `None` when the list is empty.
- `to_list()` returns the values from the first element to the last, and
  `to_list_backwards()` returns them from the last to the first.
- `length()` and `is_empty()` report how many elements the list holds.

A handle names its element for as long as that element stays in the list.
Once the element is removed the handle is stale, and every operation that
takes it answers `None` or `false` and changes nothing, even after a later
insertion has taken the room the removed element left. Two elements with equal
values are two elements, each with its own handle.

Push, pop, insert, remove, get and set each take constant time, whatever the
length of the list. `to_list` and `to_list_backwards` take time proportional
to the length.

---

Solution: [`doubly_linked_list.mi`](doubly_linked_list.mi) · Tests: [`doubly_linked_list_test.mi`](doubly_linked_list_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
