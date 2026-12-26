# Gray code in Miri

Write the reflected Gray code, also called the binary reflected Gray code, and
the two conversions between a number and its Gray code.

- `gray_code_sequence(bits)` returns the 2^bits codes of `bits` bits, starting
  with 0, in which each code differs from the one before it in exactly one bit.
  The sequence is cyclic: the last code differs from the first in one bit too.
  Build it by reflection: write out the sequence for `bits − 1`, then write it
  again in reverse with the top bit set.
- `binary_to_gray(value)` returns the Gray code of a binary value.
- `gray_to_binary(code)` returns the binary value of a Gray code, the inverse
  of `binary_to_gray`.

`bits` and every value passed to the conversions must not be negative. The
sequence holds 2^bits codes, so only small `bits` are practical.

The cost is O(2^bits) time and space to build the sequence, and O(log value)
time for each conversion.

---

Solution: [`gray_code_sequence.mi`](gray_code_sequence.mi) · Tests: [`gray_code_sequence_test.mi`](gray_code_sequence_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
