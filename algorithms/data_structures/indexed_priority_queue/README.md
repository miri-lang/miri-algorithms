# Indexed priority queue in Miri

Write `IndexedPriorityQueue<T>`, a min-priority queue over the indices 0 to
capacity - 1, each held at most once together with a key, that can lower the
key of an index it holds without searching for it. Shortest-path and
minimum-spanning-tree searches use it to keep one entry per vertex and lower
that entry's distance in place (the "decrease-key" operation). Keys may be of
any type that can be compared.

- `IndexedPriorityQueue<T>(capacity)` creates an empty queue for the indices
  0 to `capacity` - 1. A negative capacity stops the program.
- `push(index, key)` adds `index` with `key`, in O(log n).
- `pop()` removes and returns the index with the smallest key together with
  that key, as a pair, in O(log n), or `None` when the queue is empty.
- `peek()` returns that pair without removing it, in O(1), or `None` when the
  queue is empty.
- `decrease_key(index, key)` lowers the key held with `index` to `key`, in
  O(log n). A key equal to the current one is allowed and changes nothing.
- `remove(index)` takes `index` out and returns the key it was held with, in
  O(log n), or `None` when `index` is not held.
- `contains(index)` and `key_of(index)` report, in O(1), whether `index` is
  held and with which key (`None` when it is not).
- `length()` and `is_empty()` report how many indices are held.

An index that has been popped or removed may be pushed again. Of indices with
equal keys, any one may come out first.

Calls that break the contract stop the program: an index below 0 or not below
the capacity, in any call that takes one; `push` of an index already held;
`decrease_key` of an index not held, or with a key greater than the current
one.

---

Solution: [`indexed_priority_queue.mi`](indexed_priority_queue.mi) · Tests: [`indexed_priority_queue_test.mi`](indexed_priority_queue_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
