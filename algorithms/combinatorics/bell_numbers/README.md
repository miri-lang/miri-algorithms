# Bell numbers in Miri

Write `bell_numbers(last)`, which returns the Bell numbers B(0) up to
B(`last`), where B(n) counts the ways to partition a set of `n` items into
non-empty groups, also called the number of set partitions (OEIS A000110):
1, 1, 2, 5, 15, 52, 203, and so on. Build them with the Bell triangle, not
with a sum over Stirling numbers: each row starts with the last entry of the
row before, and each further entry is the sum of the entry to its left and the
entry above that one. The first entry of row `n` is B(n).

- The result has `last + 1` entries; entry `n` is B(n). With `last` of 0 the
  result is `[1]`, since the empty set has one partition.
- The answer is optional. It is `None` when a Bell number does not fit in an
  `int`. The largest index that fits is 25, with B(25) = 4638590332229999353,
  and 26 is refused. Every sum is checked before it is stored, so nothing
  overflows on the way.
- `last` must not be negative; a negative `last` stops the program.

Building the numbers up to `n` takes O(n²) additions, and only the row before
is kept while the triangle grows.

---

Solution: [`bell_numbers.mi`](bell_numbers.mi) · Tests: [`bell_numbers_test.mi`](bell_numbers_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
