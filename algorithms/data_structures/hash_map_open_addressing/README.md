# Hash map with open addressing in Miri

Write `OpenAddressingMap<K, V>`, a map from keys to values that keeps every
entry directly in one table of slots, with no lists hanging off the slots.
Keys are any type that can be hashed and compared for equality. Collisions
are resolved by linear probing: a key whose home slot is taken goes into the
next free slot after it, wrapping around at the end of the table.

- `set(key, value)` stores a value, replacing the one already held under that
  key.
- `get(key)` returns the value under `key`, or `None` when the key is absent.
- `contains(key)` reports whether the key has a value.
- `remove(key)` deletes the key and its value and returns whether the key was
  present. Removal must not break the search for any other key, so a removed
  slot is marked as a tombstone instead of being emptied.
- `keys()` returns every key once, in no particular order.
- `length()` and `is_empty()` report how many entries are held, and
  `capacity()` the number of slots, which starts at 8.

The table is rebuilt before live entries and tombstones together would fill
more than three quarters of it: at twice the size when the live entries need
the room, at the same size when dropping the tombstones is enough, so a long
run of inserts and removals does not grow the table without bound. `set`,
`get` and `remove` take O(1) expected time, with rebuilding amortized over
the inserts that caused it.

---

Solution: [`hash_map_open_addressing.mi`](hash_map_open_addressing.mi) · Tests: [`hash_map_open_addressing_test.mi`](hash_map_open_addressing_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
