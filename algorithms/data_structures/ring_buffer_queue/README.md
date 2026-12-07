# Ring buffer queue in Miri

Write `RingBufferQueue<T>`, a first-in, first-out queue with a fixed capacity,
also called a circular buffer. Its storage is allocated once when the queue is
made, and the two ends wrap around it, so no operation moves the elements
held.

- `RingBufferQueue<T>(capacity)` makes an empty queue that holds at most
  `capacity` elements. A capacity below one stops the program.
- `enqueue(item)` adds an element at the back and returns `true`, or returns
  `false` and leaves the queue unchanged when it is full.
- `dequeue()` removes and returns the element at the front, or `None` when
  the queue is empty.
- `peek()` returns the element at the front without removing it, or `None`
  when the queue is empty.
- `length()`, `capacity()`, `is_empty()` and `is_full()` report how many
  elements are held and how many fit.

Every operation runs in O(1), and the queue uses O(capacity) space whatever
it holds.

---

Solution: [`ring_buffer_queue.mi`](ring_buffer_queue.mi) · Tests: [`ring_buffer_queue_test.mi`](ring_buffer_queue_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
