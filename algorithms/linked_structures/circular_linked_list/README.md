# Circular linked list in Miri

A circular linked list, also called a ring, is a linked list whose last
element links back to its first, so the list has no end: every element has a
successor, and walking on from the last element returns to the first. Rings
suit cyclic schedules and the Josephus problem, in which people stand in a
circle and every k-th one is removed until one is left. Write
`CircularList<T>`, a ring of values of any type, with these operations:

- `CircularList()` creates an empty ring.
- `push_back(value)` adds an element after the last one, so that a walk from
  the entry reaches it last, and returns its handle.
- `insert_after(handle, value)` adds an element right after the element that
  `handle` names and returns its handle, or `None` when `handle` is stale.
- `remove_after(handle)` removes the element that follows the one `handle`
  names, wrapping from the last element to the first, and returns its value.
  When `handle` names the only element, that element is removed. Returns
  `None` when `handle` is stale.
- `pop_front()` removes the entry, the first element a walk reaches, and
  returns its value, or `None` when the ring is empty. The element after the
  entry becomes the entry.
- `rotate(steps)` moves the entry `steps` places round the ring: forward for a
  positive count, backward for a negative one. It does nothing on an empty
  ring.
- `front()` and `back()` return the handle of the entry and of the element
  before it, or `None` when the ring is empty.
- `get(handle)` returns the value of the element that `handle` names, or
  `None` when `handle` is stale. `next_of(handle)` returns the handle of the
  element after it, wrapping round, or `None` when `handle` is stale.
- `to_list()` returns the values from the entry round to the element before
  it.
- `length()` and `is_empty()` report how many elements the ring holds.

A handle names its element for as long as that element stays in the ring.
Once the element is removed the handle is stale, and every operation that
takes it answers `None` and changes nothing, even after a later insertion has
taken the room the removed element left.

`front`, `back`, `get`, `next_of`, `push_back`, `insert_after`, `remove_after`
and `pop_front` each take constant time. `rotate` takes time proportional to
its step count, taken modulo the length, and `to_list` takes time proportional
to the length.

---

Solution: [`circular_linked_list.mi`](circular_linked_list.mi) · Tests: [`circular_linked_list_test.mi`](circular_linked_list_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
