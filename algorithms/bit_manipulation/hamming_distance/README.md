# Hamming distance between integers in Miri

Write the Hamming distance between two integers, the number of bit positions in
which they differ, and the total Hamming distance over a list of integers, the
sum of the distance over every pair. The Hamming distance is named after
Richard Hamming, who introduced it for error-correcting codes.

- `hamming_distance(first, second)` takes two `u64` and returns the number of
  bit positions where they differ, from 0 for equal words to 64. It is the
  population count of `first ^ second`, counted with Kernighan's loop.
- `total_hamming_distance(values)` takes a list of `u64` and returns the sum of
  `hamming_distance` over every pair of its values. It counts per bit position:
  for a bit set in `ones` of the `n` values, exactly `ones * (n - ones)` pairs
  differ in it. Each of the 64 bit positions is tested with a power of two.
- A signed value is compared through its 64-bit two's complement pattern; convert
  with `as u64` first. A list of fewer than two values has a total of 0.

The cost is O(k) for one distance with k differing bits, and O(64 n) for a total
over n values.

---

Solution: [`hamming_distance.mi`](hamming_distance.mi) · Tests: [`hamming_distance_test.mi`](hamming_distance_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
