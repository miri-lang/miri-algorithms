# Population count in Miri

Write the population count of a 64-bit word: the number of its bits that are
1. It is also called the Hamming weight or the bit count.

- `population_count(word)` takes a `u64` and returns an `int` from 0 for zero
  to 64 for a word with every bit set.
- Count with Kernighan's loop: each pass clears the lowest set bit, because
  `word & (word - 1)` is the word with its lowest 1 turned to 0. Stop when the
  word is zero. The loop therefore runs once per set bit.
- A signed value is counted through its 64-bit two's complement pattern. The
  function takes `u64`, so the caller converts with `as u64`: -1 has 64 set
  bits and -2 has 63.

The cost is O(k) for a word with k set bits, at most 64 passes, and O(1) space.

---

Solution: [`population_count.mi`](population_count.mi) · Tests: [`population_count_test.mi`](population_count_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
