# Persistent list in Miri

Write a persistent singly linked list, also called a cons list or an immutable
linked list, as a recursive enum `PersistentList<T>` with two variants: `Empty`,
and `Cons(first, rest)` holding an element and the rest of the list. No
operation changes a list: each returns a new one, and new lists share the
cells of the old ones wherever they can, so every earlier list stays usable and
unchanged.

Write these functions over it:

- `prepend(list, item)` returns a list with `item` in front of `list`, in O(1),
  sharing all of `list`.
- `head(list)` returns the first element and `tail(list)` the list without it,
  both in O(1); both return `None` for the empty list.
- `length(list)` returns the number of elements.
- `get(list, index)` returns the element at a position counted from the
  front, or `None` when the position is negative or past the end.
- `contains(list, item)` returns whether an element equal to `item` is held.
- `reverse(list)` returns the elements in the opposite order.
- `concatenate(first, second)` returns the elements of `first` followed by
  those of `second`, in time proportional to the length of `first`, sharing
  all of `second`.
- `from_list(items)` and `to_list(list)` convert from and to a built-in list,
  keeping the order.

Every operation that walks the list must handle lists of thousands of
elements without running out of stack.

---

Solution: [`persistent_list.mi`](persistent_list.mi) · Tests: [`persistent_list_test.mi`](persistent_list_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
