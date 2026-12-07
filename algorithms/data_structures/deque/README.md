# Deque in Miri

Write `Deque<T>`, a double-ended queue that adds and removes elements at both
ends, for any element type. Store the elements in a ring buffer that doubles
its capacity when it is full, so no operation shifts the elements it holds.

- `push_front(item)` and `push_back(item)` add an element at either end, in
  amortized O(1).
- `pop_front()` and `pop_back()` remove and return the element at either end
  in O(1), or `None` when the deque is empty.
- `peek_front()` and `peek_back()` return the element at either end without
  removing it, in O(1), or `None` when the deque is empty.
- `get(index)` returns the element `index` places behind the front in O(1),
  or `None` when `index` is negative or not less than the length.
- `length()` and `is_empty()` report how many elements are held.

Pushing only at the back and popping at the front makes it a queue; pushing
and popping at the same end makes it a stack.

---

Solution: [`deque.mi`](deque.mi) · Tests: [`deque_test.mi`](deque_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
