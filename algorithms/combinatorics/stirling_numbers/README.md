# Stirling numbers in Miri

Write the two triangles of Stirling numbers, as rows built from the row
before each. Each triangle has a single 1 in row 0, and every later entry is
the sum of the two entries above it, each weighted by a small factor.

- The unsigned Stirling numbers of the first kind c(n, k) count the
  permutations of `n` items with exactly `k` cycles (OEIS A132393). Built by
  c(n, k) = c(n − 1, k − 1) + (n − 1) · c(n − 1, k).
- The Stirling numbers of the second kind S(n, k) count the ways to split `n`
  items into `k` non-empty unlabelled groups (OEIS A008277). Built by
  S(n, k) = S(n − 1, k − 1) + k · S(n − 1, k).

Named after James Stirling, the two kinds are what counting cycles and counting
set partitions need.

- `stirling_first_kind_triangle(last)` returns rows 0 to `last`, so row `n`
  has `n + 1` entries, from c(n, 0) to c(n, n). A row's entries include a 0 for
  k = 0 once n ≥ 1.
- `stirling_second_kind_triangle(last)` does the same for S(n, k).
- Both answer `None` when an entry does not fit in an `int`. Every entry is
  checked as it is computed. The first kind's row 21 is refused, since its
  entries sum to 21!; the second kind's row 26 is refused, since its entries
  sum to the Bell number B(26).
- `last` must not be negative; a negative `last` stops the program.

Building rows up to `n` takes O(n²) time and O(n²) space for the rows kept.

---

Solution: [`stirling_numbers.mi`](stirling_numbers.mi) · Tests: [`stirling_numbers_test.mi`](stirling_numbers_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
