# Rod cutting in Miri

Write `rod_cutting(prices)`, which decides how to cut a rod into pieces to
earn the most when every piece is sold. `prices[i]` is the price of a piece of
length i + 1, and the rod's length is the number of prices. Return a
`Cutting`: the best `revenue` and the lengths of the `pieces` the rod is cut
into.

- Leaving the rod whole counts as one piece.
- List the pieces longest first. Of several cuttings that earn the most,
  return the one whose pieces are longest earliest: with prices 1, 2, 3, 4, 5,
  6 every cutting earns 6, and the answer is the whole rod.
- An empty price list is a rod of length zero: revenue 0 and no pieces.
- Prices may be zero or negative; the best revenue must fit in an int.
- Use dynamic programming in O(n^2) time for a rod of length n, keeping one
  row of revenues and one row of chosen first pieces: O(n) space.

---

Solution: [`rod_cutting.mi`](rod_cutting.mi) · Tests: [`rod_cutting_test.mi`](rod_cutting_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
