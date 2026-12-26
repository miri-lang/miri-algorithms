# Integer partitions in Miri

A partition of a whole number n is a way to write n as a sum of positive
whole numbers, the parts, where the order of the parts does not matter. The
number of partitions of n is written p(n). Write `partition_count(n)`, which
returns p(n), and `partitions(n)`, which lists every partition of n.

- `partition_count(n)` takes `n`, which must not be negative. Count the
  partitions with a table over part sizes: each size, in turn, adds its ways
  to every larger total. It returns the count as an optional: `None` when it
  does not fit in an `int`. p(0) is 1, and the largest count that fits is
  p(405) = 9147679068859117602, so `partition_count(406)` is `None`.
- `partitions(n)` returns every partition of `n` as a list of its parts in
  non-increasing order, and lists the partitions in reverse lexicographic
  order. For n = 4 the result is `[4]`, `[3, 1]`, `[2, 2]`, `[2, 1, 1]` and
  `[1, 1, 1, 1]`. The partition of 0 is the empty list, and it is the only
  partition of 0.
- `n` must not be negative for either function; a negative `n` stops the
  program.
- Cost: O(n^2) for the count. The listing takes time proportional to the
  total length of the partitions it builds, so O(n^2 * p(n)) at most.

---

Solution: [`integer_partitions.mi`](integer_partitions.mi) · Tests: [`integer_partitions_test.mi`](integer_partitions_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
