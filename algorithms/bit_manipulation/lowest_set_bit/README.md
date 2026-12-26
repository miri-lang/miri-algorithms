# Lowest set bit in Miri

Write the lowest set bit of a 64-bit word: its value, its position, and the
word with that bit cleared. It is also called the lowest one bit.

- `lowest_set_bit(word)` takes a `u64` and returns the value of its lowest set
  bit, such as 4 for 0b10100, or `None` for zero, which has no set bit. The value
  is `word & -word`, with the negation written as a subtraction from zero that
  wraps.
- `lowest_set_bit_position(word)` returns the position of that bit counted from 0
  at the ones place, such as 2 for 0b10100, or `None` for zero. It tests each
  power of two in turn, built by doubling, until one is set in the word.
- `clear_lowest_set_bit(word)` returns the word with its lowest set bit cleared,
  which is `word & (word - 1)`. Zero has no set bit to clear and returns 0.

The cost is O(1) for the value and the clearing, and O(p) for a position p.

---

Solution: [`lowest_set_bit.mi`](lowest_set_bit.mi) · Tests: [`lowest_set_bit_test.mi`](lowest_set_bit_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
