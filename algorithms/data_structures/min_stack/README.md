# Min stack in Miri

Write `MinStack<T>`, a last-in, first-out stack that can also report its
smallest element in O(1), for any element type that can be compared.

- `push(item)` puts an element on top, in amortized O(1).
- `pop()` removes and returns the top element in O(1), or `None` when the
  stack is empty.
- `peek()` returns the top element without removing it, in O(1), or `None`
  when the stack is empty.
- `minimum()` returns the smallest element currently held, in O(1), or
  `None` when the stack is empty. It must stay correct after any pop,
  including when the minimum appears more than once.
- `length()` and `is_empty()` report how many elements are held.

The space used is O(n) for n elements.

---

Solution: [`min_stack.mi`](min_stack.mi) · Tests: [`min_stack_test.mi`](min_stack_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
