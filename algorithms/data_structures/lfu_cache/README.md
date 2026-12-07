# LFU cache in Miri

Write `LfuCache<K, V>`, a least frequently used cache: it holds at most a
fixed number of entries, counts how many times each entry is used, and when a
new key arrives while it is full, it evicts the entry with the fewest uses.
Among entries used equally often, it evicts the one whose last use is the
oldest. Keys are any type that can be hashed and compared for equality.

- `LfuCache(capacity)` creates an empty cache; a capacity below one stops the
  program.
- `put(key, value)` stores a value and counts as a use. A new key starts at
  one use, so it is the first candidate for eviction until it is used again.
  Putting a key that is already held replaces its value and evicts nothing.
- `get(key)` returns the value under `key`, or `None` when the key is absent,
  and counts as a use of that entry.
- `peek(key)` and `contains(key)` look an entry up without counting as a use.
- `uses_of(key)` returns how many times the entry has been used, counting the
  `put` that stored it, or `None` when the key is absent.
- `length()` and `capacity()` report how many entries are held and how many
  fit.

Every operation takes O(1) expected time: evicting must not search the
entries for the one with the fewest uses.

---

Solution: [`lfu_cache.mi`](lfu_cache.mi) · Tests: [`lfu_cache_test.mi`](lfu_cache_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
