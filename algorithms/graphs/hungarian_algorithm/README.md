# Hungarian algorithm in Miri

The Hungarian algorithm, also called the Kuhn–Munkres algorithm, solves the
assignment problem: given a square table of costs, match each row with a
different column so that the total of the matched costs is as small as
possible. Typical uses are giving jobs to workers, or pairing items in two
sets. Kuhn named it after the Hungarian mathematicians whose earlier work it
builds on, and Munkres showed that it runs in polynomial time.

The costs are given as a square matrix of integers: `costs[row][column]` is the
cost of giving that row that column. Costs may be zero or negative.

Write `minimum_cost_assignment(costs)`. It returns a `Result`:

- On success, an `Assignment` with two fields. `columns` holds, for each row,
  the column given to it, counting from zero, so that every column is used by
  exactly one row. `total_cost` is the sum of the costs of those cells. When
  several assignments have the least cost, any one of them is correct.
- When the matrix is not square, an error.

A matrix with no rows gives the empty assignment with total cost `0`. A
single cell gives that cell's cost. The matrix is not changed.

The algorithm runs in O(n^3) time for an n-by-n matrix. Rows are assigned one
at a time, and each assignment is found by a search that uses potentials to
keep every compared cost non-negative.

---

Solution: [`hungarian_algorithm.mi`](hungarian_algorithm.mi) · Tests: [`hungarian_algorithm_test.mi`](hungarian_algorithm_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
