# Bloom filter in Miri

A Bloom filter, also called a Bloom set, answers whether a string may be in a
set without storing the strings: it holds `m` bits, and each string sets `k` of
them. It never says no to a string that was added, but it sometimes says yes
to one that was not.

Write a `BloomFilter` class over strings, with these operations:

- `BloomFilter(bit_count, hash_count)` starts an empty filter of `bit_count`
  bits, where each string sets `hash_count` of them. Both must be at least 1.
- `add(key)` adds a string. Adding the same string again changes nothing.
- `might_contain(key)` returns false if the string was certainly never added,
  and true if it was added or is a false positive. An empty filter contains
  nothing, and the empty string can be added like any other.
- `bit_count()` returns the number of bits.

The `k` bit positions of a string come from two hashes of it by double
hashing: the `i`-th position is `(h1 + i * h2) mod m`. Hash each string over its
code points, not its UTF-8 bytes: FNV-1a from the standard offset basis gives
`h1`, and FNV-1a from a different start gives `h2`, made odd so that the
positions differ. Each FNV-1a result is then spread by two multiplications
folded in with an exclusive or, so that the high bits depend on every bit.

Also write these functions for choosing a size:

- `optimal_bit_count(expected_keys, rate)` returns the number of bits for
  `expected_keys` strings at a false-positive rate of `rate`:
  `ceil(-n ln p / (ln 2)^2)`. For 1000 strings at one percent it is 9586.
- `optimal_hash_count(bit_count, expected_keys)` returns the number of hashes
  that suits the filter: `round(m / n * ln 2)`, and at least 1. For 9586 bits
  and 1000 strings it is 7.
- `expected_false_positive_rate(bit_count, hash_count, keys)` returns the rate
  that `keys` strings give: `(1 - e^(-k n / m))^k`.

The rate of a sized filter must come out near the expected rate on strings
never added. A filter sized for 1000 strings at one percent, holding those
1000 strings, should say yes to about one in a hundred of 10 000 other strings.

---

Solution: [`bloom_filter.mi`](bloom_filter.mi) · Tests: [`bloom_filter_test.mi`](bloom_filter_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
