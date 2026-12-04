# Perfect squares in Miri

Write `perfect_squares(n)`, which returns the fewest perfect squares (1, 4,
9, 16, ...) that add up to `n`, also called the least squares sum problem.
The squares are returned themselves, not only counted: 12 is
`[4, 4, 4]`, not `[9, 1, 1, 1]`.

- `n` must not be negative. Zero is the sum of no squares: an empty list.
- The squares come largest first. Of several shortest lists, return the one
  whose squares are largest earliest: 50 is `[49, 1]`, not `[25, 25]`.
- Use dynamic programming over the numbers 0 to n in O(n * sqrt(n)) time,
  keeping only one row of counts and one row of chosen squares: O(n) space.

By Lagrange's four-square theorem no list is longer than four.

---

Solution: [`perfect_squares.mi`](perfect_squares.mi) · Tests: [`perfect_squares_test.mi`](perfect_squares_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
