# Monotonic queue in Miri

Write `MonotonicQueue<T>`, a first-in, first-out queue that reports its
largest element in O(1), for any element type that can be compared. It is the
structure behind the sliding window maximum: push each new value, pop the one
that leaves the window, and read the maximum.

- `push(item)` adds an element at the back.
- `pop()` removes and returns the oldest element, or `None` when the queue is
  empty.
- `peek()` returns the oldest element without removing it, or `None` when
  the queue is empty.
- `maximum()` returns the largest element currently held, in O(1), or `None`
  when the queue is empty. It must stay correct when the maximum appears more
  than once and one copy is popped.
- `length()` and `is_empty()` report how many elements are held.

`push` and `pop` must run in amortized O(1), so a window sliding over n
values costs O(n) in all.

---

Solution: [`monotonic_queue.mi`](monotonic_queue.mi) · Tests: [`monotonic_queue_test.mi`](monotonic_queue_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
