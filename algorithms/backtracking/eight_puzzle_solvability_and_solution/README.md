# Eight puzzle solver in Miri

Write two functions for the eight puzzle, the 3 × 3 version of the fifteen
puzzle (also called the sliding tile puzzle). The board holds the tiles 1 to
8 and one blank square; a move slides a tile that is next to the blank, above,
below, left or right of it, into the blank. A board is given as a list of
nine numbers read row by row, with 0 for the blank, and it is solved when it
reads `[1, 2, 3, 4, 5, 6, 7, 8, 0]`.

- `is_solvable(board)` returns whether the board can be solved. Decide it
  without searching, from the parity of the number of pairs of tiles that
  stand in the wrong order when the tiles are read row by row without the
  blank: exactly the boards with an even count can be solved. A list that is
  not the numbers 0 to 8, each once, is not a board and cannot be solved.
- `shortest_solution(board)` returns a shortest solution as the tiles to
  slide, in order, or `None` when the board cannot be solved. A solved board
  needs no moves. Of several shortest solutions, return the first when their
  moves are compared in turn, a tile from above the blank coming before one
  from below, then left, then right: `[1, 2, 3, 4, 5, 6, 0, 7, 8]` is solved
  by `[7, 8]`.
- Search with IDA*, a depth-first search bounded by the moves made plus the
  sum of the tiles' distances from their goal squares, so that memory stays
  proportional to the length of the solution. Every board can be solved in
  at most 31 moves, and the search must find those in reasonable time.
- Leave the caller's board unchanged.

---

Solution: [`eight_puzzle_solvability_and_solution.mi`](eight_puzzle_solvability_and_solution.mi) · Tests: [`eight_puzzle_solvability_and_solution_test.mi`](eight_puzzle_solvability_and_solution_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
