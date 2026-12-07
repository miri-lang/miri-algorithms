# Hash map with separate chaining in Miri

Write `ChainingMap<K, V>`, a map from keys to values built as a table of
buckets, where each bucket holds the entries whose keys hash to it. Keys are
any type that can be hashed and compared for equality.

- `set(key, value)` stores a value, replacing the one already held under that
  key.
- `get(key)` returns the value under `key`, or `None` when the key is absent.
- `contains(key)` reports whether the key has a value.
- `remove(key)` deletes the key and its value and returns whether the key was
  present.
- `keys()` returns every key once, in no particular order.
- `length()` and `is_empty()` report how many entries are held, and
  `bucket_count()` how many buckets the table has.

The table starts with 8 buckets. As soon as the entries outnumber the
buckets, the bucket count doubles and every entry moves to the bucket its
hash picks in the larger table. `set`, `get` and `remove` take O(1) expected
time, with the doubling amortized over the inserts that caused it.

---

Solution: [`hash_map_chaining.mi`](hash_map_chaining.mi) · Tests: [`hash_map_chaining_test.mi`](hash_map_chaining_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
