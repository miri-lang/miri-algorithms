# Adler-32 checksum in Miri

Write the Adler-32 checksum of a list of bytes, the checksum defined in RFC 1950
and used by zlib. It is a fast checksum, not a cryptographic hash.

- Two sums run over the bytes. `A` starts at `1` and adds each byte. `B` starts
  at `0` and adds the current value of `A` after each byte. Both are taken
  modulo `65521`, the largest prime below `2^16`.
- The checksum is `B * 65536 + A`, as a 32-bit unsigned integer.
- `adler32(bytes)` returns the checksum. The checksum of no bytes is `1`.

The results must match the published values: the empty input gives `1`,
`"Wikipedia"` gives `0x11E60398`, and `"a"` gives `0x00620062`.

---

Solution: [`adler32.mi`](adler32.mi) · Tests: [`adler32_test.mi`](adler32_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
