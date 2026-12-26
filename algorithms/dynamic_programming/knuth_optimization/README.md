# Knuth optimization in Miri

Write `knuth_optimization(piles)`, which finds the least cost of merging a row
of piles into a single pile. The method is Knuth's optimization of an interval
dynamic programme: it finds the same answer as trying every split point, in
quadratic rather than cubic time. The problem is also called the optimal merge
of a row of piles, or stone merging.

- The piles are a row, `piles[0]` to `piles[n - 1]`, each a number of stones.
- A merge joins two neighbouring piles, or two neighbouring groups of piles,
  into one. Its cost is the total number of stones in the two groups.
- Return the least total cost of merging the whole row into one pile. Several
  orders of merges can reach it; only the cost is asked for.
- With no piles, or a single pile, nothing needs merging and the cost is 0.
- Each pile must be zero or more stones; a negative pile stops the program.
- The cost of merging a run of piles is its total plus the cheapest costs of
  its two parts, for the best point at which to split it. The best split of a
  run lies between the best splits of the two runs one pile shorter, so each
  run tries only that window of split points. Use dynamic programming over the
  runs in O(n^2) time and O(n^2) space for n piles.
- The list passed in is left as it was.

---

Solution: [`knuth_optimization.mi`](knuth_optimization.mi) · Tests: [`knuth_optimization_test.mi`](knuth_optimization_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
