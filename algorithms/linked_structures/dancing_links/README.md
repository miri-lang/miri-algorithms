# Dancing links in Miri

Also called Knuth's Algorithm X with dancing links. Write `ExactCover`, a solver
for the exact cover problem: given a 0-1 matrix, choose rows so that every
column has exactly one chosen row with a 1 in it, and report every such choice.
Many puzzles are exact cover problems in disguise. Placing n queens so that no
two attack each other is one: each row and each column must hold exactly one
queen, and each diagonal at most one.

- `ExactCover(primary, secondary, rows)` builds the solver. Columns are numbered
  from 0, the `primary` columns first, then the `secondary` columns. A primary
  column must be covered by exactly one chosen row. A secondary column may be
  covered by at most one chosen row, or by none. `rows` is a list with one entry
  per row of the matrix, and each entry lists the columns that row covers, each
  column once. Row indices count from 0 in the order of `rows`.
- `solutions()` returns every solution. A solution is the sorted list of the row
  indices chosen, and the solutions come in the order the search finds them. A
  matrix with no solution gives an empty list. A matrix with no columns has one
  solution, the empty one. Calling `solutions()` again gives the same answer.

The solver chooses, at each step, the primary column with the fewest rows left
to cover it, and tries each of its rows in turn, backing up when a column can no
longer be covered. A row that covers no column, names a column outside the
matrix, or names a column twice stops the program when the solver is built.

Exact cover is NP-complete, so the time is exponential in the worst case. Each
step of the search costs time proportional to the cells it covers or uncovers,
and the structure takes O(number of ones + number of columns) space.

---

Solution: [`dancing_links.mi`](dancing_links.mi) · Tests: [`dancing_links_test.mi`](dancing_links_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
