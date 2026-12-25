# Count-min sketch in Miri

A count-min sketch, also called a Count-Min sketch, estimates how often each
key occurs in a stream using fixed memory, far less than a count per key. It
keeps `depth` rows of `width` counters. Each row hashes a key to one of its
counters, so every key is counted in several counters at once, and shares some
of them with other keys.

Write a `CountMinSketch` class over strings, with these operations:

- `CountMinSketch(width, depth)` starts an empty sketch. Both must be at least 1.
- `add(key, count)` adds `count` to the count of `key`, in one counter of each
  row. The count must not be negative.
- `estimate(key)` returns the least of the key's counters across the rows. A
  key never added estimates zero unless other keys share all its counters.

The estimate never falls below the true count. Adding a key in one batch or
one at a time gives the same estimates.

Each row takes its column from two hashes of the key by double hashing: the
column of row `i` is `(h1 + i * h2) mod width`. Hash each key over its code
points, not its UTF-8 bytes: FNV-1a from the standard offset basis gives `h1`,
and FNV-1a from a different start gives `h2`, made odd. Each FNV-1a result
is then spread by two multiplications folded in with an exclusive or, so that
the high bits depend on every bit.

Also write these functions for choosing the dimensions:

- `width_for(epsilon)` returns `ceil(e / epsilon)`. For an error of one percent
  of the total it is 272.
- `depth_for(delta)` returns `ceil(ln(1 / delta))`, the rows that keep the
  failure probability at most `delta`. For one percent it is 5.

With those dimensions, an estimate exceeds the true count by more than
`epsilon` times the total of all counts with probability at most `delta`.

---

Solution: [`count_min_sketch.mi`](count_min_sketch.mi) · Tests: [`count_min_sketch_test.mi`](count_min_sketch_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
