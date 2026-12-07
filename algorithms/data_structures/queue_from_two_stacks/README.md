# Queue from two stacks in Miri

Write `QueueFromTwoStacks<T>`, a first-in, first-out queue built from two
last-in, first-out stacks and nothing else, for any element type. The stacks
may only be pushed, popped and inspected at the top.

- `enqueue(item)` adds an element at the back.
- `dequeue()` removes and returns the oldest element, or `None` when the
  queue is empty.
- `peek()` returns the oldest element without removing it, or `None` when
  the queue is empty.
- `length()` and `is_empty()` report how many elements are held.

Every operation must run in amortized O(1): over any sequence of operations,
each element is moved between the stacks at most once.

---

Solution: [`queue_from_two_stacks.mi`](queue_from_two_stacks.mi) · Tests: [`queue_from_two_stacks_test.mi`](queue_from_two_stacks_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
