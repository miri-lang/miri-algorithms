# Knight's tour in Miri

Write `knights_tour(n, start_row, start_column)`, which finds a path for a
chess knight that visits every square of an n by n board exactly once,
starting from a given square. Guide the search with Warnsdorff's rule and
back up from dead ends.

- Rows and columns are numbered from zero. Return the tour as a board: the
  number on each square is the move at which the knight reaches it, 0 on the
  start square and n * n - 1 on the last. The tour need not return to its
  start.
- Warnsdorff's rule: from each square, move first to the unvisited square
  with the fewest onward moves to unvisited squares. Break ties by the order
  of the knight's moves clockwise from two rows up and one column right:
  (-2, 1), (-1, 2), (1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1).
  When a square has no way on, back up and try the next candidate, so that
  `None` is returned only when no tour exists.
- A 1 by 1 board is a tour of its own; boards of 2, 3 and 4 squares a side
  have none. A knight alternates colours, so on a board with an odd number
  of squares a tour must start where row + column is even: refuse any other
  start at once instead of searching. A start outside the board has no tour.
- From a corner of a 5 by 5 board the first row of the tour is
  `0 13 8 19 2`.

---

Solution: [`knights_tour.mi`](knights_tour.mi) · Tests: [`knights_tour_test.mi`](knights_tour_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
