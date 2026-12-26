# Tic-tac-toe minimax in Miri

Tic-tac-toe, also called noughts and crosses, is small enough to search every
game from any position. Minimax finds the best play for both sides: the side to
move picks the reply that is best for it, assuming the opponent picks the reply
that is worst for it. Negamax and alpha-beta pruning are the usual ways to write
that search. Write `best_move(board)` and `game_value(board)` for the Miri
programming language, a statically typed, natively compiled programming language
with first-class GPU programming.

The board is a list of nine cells, read row by row, each one `Empty`, `Cross`
or `Nought`. Cell 4 is the centre and cell 2 the top right. Cross moves first,
so the side to move is Cross when both sides have made the same number of marks,
and Nought when Cross has made one more. A line is three marks of one side in a
row, a column or a diagonal, and the game ends at the first line or when the board is full.

- `game_value(board)` returns `Result.Ok` with the value for the side to move:
  `1` when that side can force a win, `0` when best play is a draw, and `-1`
  when the opponent can force a win. A position that already has a line is a loss
  for the side to move.
- `best_move(board)` returns `Result.Ok` with the index of a best move for the
  side to move, and the lowest index when several moves are equally good. It
  returns `Result.Ok(None)` when the game is already over, by a line or a full board.
- Both return `Result.Err` with a message when the board does not have nine
  cells, or when its marks cannot come from alternating play that starts with Cross.
- Neither changes the board it is given.

The search may prune branches that cannot change the answer, but it must not
read more positions than the full game tree from the empty board, which has
549,946 of them.

---

Solution: [`tic_tac_toe_minimax.mi`](tic_tac_toe_minimax.mi) · Tests: [`tic_tac_toe_minimax_test.mi`](tic_tac_toe_minimax_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
