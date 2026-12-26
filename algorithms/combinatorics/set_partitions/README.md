# Set partitions in Miri

A partition of a set splits its items into non-empty blocks, so that every
item is in exactly one block. Also called the partitions of a set. Write `set_partitions(items)`, which lists every partition of a list,
and two counts: `bell_number(n)`, the number of partitions of n items, and
`stirling_second_kind(n, k)`, the number of partitions of n items into exactly
k blocks.

- `set_partitions(items)` returns every partition of the list, each as a list
  of blocks, and each block keeps the order of `items`. Items are told apart by
  position, so equal items give separate partitions: `[1, 1]` has two,
  `[[1, 1]]` and `[[1], [1]]`.
- The partitions come in restricted growth order: each partition is written as
  block labels, the first item is in block 0, and each later item is in an
  existing block or the next new one. For `[1, 2, 3]` the result is
  `[[1, 2, 3]]`, `[[1, 2], [3]]`, `[[1, 3], [2]]`, `[[1], [2, 3]]` and
  `[[1], [2], [3]]`. The empty list has one partition, the one with no blocks.
- `bell_number(n)` returns the Bell number B(n) as an optional, `None` when it
  does not fit in an `int`. B(0) is 1, and B(25) = 4638590332229999353 is the
  largest that fits, so `bell_number(26)` is `None`.
- `stirling_second_kind(n, k)` returns S(n, k) as an optional, `None` when it
  does not fit in an `int`. S(0, 0) is 1; S(n, k) is 0 for a non-empty set with
  no blocks, and when k is greater than n. S(n, 2) = 2^(n - 1) - 1, so the
  count for two blocks fits up to n = 64 and `stirling_second_kind(65, 2)` is
  `None`.
- `n` and `k` must not be negative for the counting functions; a negative
  argument stops the program.
- Work for any element type, and leave the caller's list unchanged.
- Cost: O(n * B(n)) to list the partitions of n items; O(n * k) for
  S(n, k); O(n^2) for B(n).

---

Solution: [`set_partitions.mi`](set_partitions.mi) · Tests: [`set_partitions_test.mi`](set_partitions_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
