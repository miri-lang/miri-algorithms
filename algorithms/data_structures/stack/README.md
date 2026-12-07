# Stack in Miri

Write `Stack<T>`, a last-in, first-out container built from scratch over a
list, for any element type.

- `push(item)` puts an element on top, in amortized O(1).
- `pop()` removes and returns the top element in O(1), or `None` when the
  stack is empty.
- `peek()` returns the top element without removing it, in O(1), or `None`
  when the stack is empty.
- `length()` and `is_empty()` report how many elements are held.

Equal elements are all kept. Popping until the stack is empty yields the
elements in the reverse of the order they were pushed.

---

Solution: [`stack.mi`](stack.mi) · Tests: [`stack_test.mi`](stack_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
