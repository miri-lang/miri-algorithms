# Fletcher-16 checksum in Miri

Write the Fletcher-16 checksum of a list of bytes, and the two check bytes that
make a message verify. Fletcher checksums are also used in network protocols
and storage formats. The checksum is fast and not cryptographic.

- Two sums run over the bytes, each taken modulo `255`. `sum1` starts at `0`
  and adds each byte. `sum2` starts at `0` and adds the current `sum1` after
  each byte.
- The checksum is `sum2 * 256 + sum1`, as a 16-bit unsigned integer. The
  checksum of no bytes is `0`.
- `check_bytes(bytes)` returns the two bytes, first one first, that appended to
  `bytes` make the checksum of the whole message `0`.

The results must match the published values: `"abcde"` gives `0xC8F0`,
`"abcdef"` gives `0x2057` and `"abcdefgh"` gives `0x0627`.

---

Solution: [`fletcher16.mi`](fletcher16.mi) · Tests: [`fletcher16_test.mi`](fletcher16_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
