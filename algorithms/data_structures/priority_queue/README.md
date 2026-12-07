# Priority queue in Miri

Write `PriorityQueue<T>`, a priority queue whose order is given by a
comparator closure rather than by the element type, backed by a binary heap
stored in a list.

- `PriorityQueue<T>(compare)` creates an empty queue. `compare(a, b)` returns
  a negative number when `a` must come out before `b`, a positive number when
  it must come out after, and zero when either order is fine. The same class
  then serves as a min-queue, a max-queue, or a queue of records ordered by one
  of their fields.
- `push(item)` adds an element in O(log n) comparisons.
- `pop()` removes and returns the element the comparator ranks first, in
  O(log n) comparisons, or `None` when the queue is empty.
- `peek()` returns that element without removing it, in O(1), or `None` when
  the queue is empty.
- `length()` and `is_empty()` report how many elements are held.

Every element pushed is kept, duplicates included. Elements the comparator
ranks equal may come out in any order.

---

Solution: [`priority_queue.mi`](priority_queue.mi) · Tests: [`priority_queue_test.mi`](priority_queue_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
