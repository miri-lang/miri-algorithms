# Tic-tac-toe winner in Miri

Tic-tac-toe, also called noughts and crosses, is played on a square board. Two
players take turns to mark an empty cell, Cross first and then Nought, and the
first player to make a line of marks wins. Given a board, the task is to say
what state the game is in: whether Cross has won, Nought has won, the game is a
draw, the game is still in progress, or the board could never arise in a game.
Write `board_outcome(board, streak)` for the Miri programming language, a
statically typed, natively compiled programming language with first-class GPU
programming.

The board is a square list of rows, each row a list of cells, and each cell is
one of three values: `Empty`, `Cross` or `Nought`. A line is `streak` marks of
one player in a row, a column or a diagonal. The classic game has a 3 by 3 board
and `streak` 3, but any size from 1 to the size of the board is allowed. The
function returns `Result.Ok` with one of these outcomes:

- `CrossWins` or `NoughtWins`: that player has a line, and the board is one a
  game ends on.
- `Draw`: the board is full and neither player has a line.
- `InProgress`: no line yet, and some cell is empty.
- `Invalid`: no game of alternating play can reach the board.

A board is `Invalid` in three cases. The counts of marks do not fit alternating
play, where Cross has as many marks as Nought, or one more. Both players have a
line, which no game allows, since the first line ends the game. Or the winner's
line was already complete before the last move, so the game should have ended
earlier. The last case is found by asking whether some mark of the winner can be
taken away so that neither player has a line: if so, that mark was the winning
move, and the board is reachable; if not, the board is `Invalid`.

The function returns `Result.Err` when the board has no rows, when a row does
not have as many cells as there are rows, or when `streak` is less than 1 or
more than the size of the board. The board is not changed.

The cost is O(n⁴ × streak) time for an `n` by `n` board, because each mark of
the winner is tried as the last move and each try searches the board for lines,
and O(n²) space for the trial copy.

---

Solution: [`tic_tac_toe_winner.mi`](tic_tac_toe_winner.mi) · Tests: [`tic_tac_toe_winner_test.mi`](tic_tac_toe_winner_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
