# LRU cache in Miri

Write `LruCache<K, V>`, a least recently used cache: it holds at most a fixed
number of entries, and when a new key arrives while it is full, it evicts the
entry whose last use is the oldest. Keys are any type that can be hashed and
compared for equality.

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

`get`, `put`, `peek` and `contains` take O(1) expected time. Keep the order
of use in slots linked to each other by index, so that an entry can be moved
to the front of the order without searching for it, and reuse an evicted
entry's slot so that the storage never grows past the capacity.

---

Solution: [`lru_cache.mi`](lru_cache.mi) · Tests: [`lru_cache_test.mi`](lru_cache_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
