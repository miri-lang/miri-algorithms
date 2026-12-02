# FNV-1a hash in Miri

Write the 64-bit FNV-1a hash.

- `fnv1a(bytes)` hashes a list of bytes: start from the offset basis
  `14695981039346656037`; for each byte, exclusive-or it into the hash, then
  multiply the hash by the prime `1099511628211`, wrapping at 64 bits.
- `fnv1a_text(text)` hashes a string through its UTF-8 bytes, so that it
  agrees with every other FNV-1a implementation on text outside ASCII too.
- `utf8_bytes(text)` returns the UTF-8 encoding of a string, one to four
  bytes per character.

The results must match the published reference vectors: the empty input
hashes to `0xcbf29ce484222325`, `"a"` to `0xaf63dc4c8601ec8c` and `"foobar"`
to `0x85944171f73967e8`.

---

Solution: [`fnv1a.mi`](fnv1a.mi) · Tests: [`fnv1a_test.mi`](fnv1a_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
