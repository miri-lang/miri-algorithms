# LRU cache with handles in Miri

A least recently used (LRU) cache holds a fixed number of entries, and when a
new key arrives while it is full, it evicts the entry whose last use is the
oldest. Write `LruCache<K, V>`, with keys of any type that can be hashed and
compared for equality:

- `LruCache(capacity)` creates an empty cache; a capacity below one stops the
  program.
- `get(key)` returns the value under `key`, or `None` when the key is absent,
  and counts as a use of that entry.
- `put(key, value)` stores a value and counts as a use. Putting a key that is
  already held replaces its value and evicts nothing.
- `peek(key)` and `contains(key)` look an entry up without counting as a use.
- `keys_by_recency()` returns the keys from the most recently used to the
  least.
- `length()` and `capacity()` report how many entries are held and how many
  fit.

`get`, `put`, `peek` and `contains` take O(1) expected time. Moving an entry
to the newest end, and evicting the oldest one, must not search the order of
use.

---

Solution: [`lru_cache_with_handles.mi`](lru_cache_with_handles.mi) · Tests: [`lru_cache_with_handles_test.mi`](lru_cache_with_handles_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
