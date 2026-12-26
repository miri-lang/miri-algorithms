# Pairing heap with decrease-key in Miri

Write `PairingHeap<T>`, a priority queue that returns its least key first and
can lower a key in place. Also called an in-place pairing heap. Keys are any
type that can be compared with `<` and `>`. Each node keeps links to its parent
and to its neighbours among its siblings, so a node can be cut out of the heap
and joined back at a new key without a search. Nodes change in place as keys
are added, lowered and removed.

- `insert(key)` adds a key and returns a handle to its node. The handle is how
  the caller refers to that key later.
- `minimum()` returns the least key, or `None` when the heap is empty. It does
  not remove the key.
- `extract_min()` removes the least key and returns it, or returns `None` when
  the heap is empty. Among equal least keys, which one goes is not specified.
  The children of the removed root are combined in two passes: neighbours are
  joined left to right, then the results are joined right to left.
- `decrease_key(handle, key)` lowers the key the handle names to `key` and
  answers `true`. It answers `false` and changes nothing when the handle is
  stale, meaning its key has already been removed. It stops the program when
  `key` is greater than the key the handle holds.
- `delete(handle)` removes the key the handle names and returns it, or returns
  `None` when the handle is stale.
- `length()` returns the number of keys. `keys()` returns every key in no
  particular order.
- `is_valid()` answers whether the heap obeys its rules: each child is not less
  than its parent, every link has a matching link back, and the root has no
  parent or siblings.

Insert, minimum and join take O(1) time. Extract-min, delete and decrease-key
take O(log n) amortised time.

---

Solution: [`pairing_heap_in_place.mi`](pairing_heap_in_place.mi) · Tests: [`pairing_heap_in_place_test.mi`](pairing_heap_in_place_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
