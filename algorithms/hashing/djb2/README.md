# djb2 hash in Miri

Write Daniel J. Bernstein's djb2 hash of a list of bytes, a simple 32-bit
string hash that is widely used in hash tables. It is also called Bernstein's
hash.

- `djb2(bytes)` starts from `5381` and, for each byte, multiplies the hash by
  `33` and adds the byte. Every step wraps at 32 bits, so the result is always a
  32-bit value. The hash of no bytes is `5381`.
- `djb2_xor(bytes)` is the xor variant: for each byte, multiply the hash by `33`,
  then exclusive-or the byte into it, again wrapping at 32 bits.

The results must match the known values: the hash of `"a"` is `177670`
(`5381 * 33 + 97`), and the hash of `"hello"` is `0x0f923099` for `djb2` and
`0x0a9cede7` for `djb2_xor`.

---

Solution: [`djb2.mi`](djb2.mi) · Tests: [`djb2_test.mi`](djb2_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
