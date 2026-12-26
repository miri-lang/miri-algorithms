# Sprague–Grundy theory in Miri

Grundy numbers, also called nim-values, give every position of a game in which
both players have the same moves a single number: a position with value zero
is lost for the player about to move, and any other is won. The Sprague–Grundy
theorem says that a sum of independent games has the exclusive or of the
values of its parts. Write the following for piles of stones in subtraction
games, where a move takes an allowed number of stones from one pile, and the player
who cannot move loses.

- `grundy_values(moves, largest)`: the Grundy number of a pile of 0, 1, ...,
  `largest` stones, as a list whose entry `n` is the value of `n` stones. The
  value of a pile is the smallest whole number that no move leads to: the mex
  of the values of the piles a move leaves. Each move takes at least one stone,
  and a move that takes more stones than the pile holds is not allowed.
- `nim_value(sizes)`: the value of a position of Nim, where a move takes any
  number of stones from one pile. A pile of n stones has the value n, so the
  value is the exclusive or of the pile sizes.
- `game_value(piles)`: the value of a position made of independent piles, each
  a `Pile` with its own stones and its own moves: the exclusive or of the
  values of the piles.
- `winning_move(piles)`: a first move that leaves a position of value zero, as
  a `Move` naming the pile by its index and the stones taken, or `None` when
  the position is already lost for the player to move.

Piles of stones are never negative. A move that takes no stones, or a negative
number of them, stops the program. When several first moves win, any one of
them may be returned.

- Use dynamic programming from zero stones up. A pile of s stones with m
  moves takes O(s * m) time and O(s) space, and the value of a position is the
  exclusive or of its piles' values.
- The piles passed in are left as they were.

---

Solution: [`sprague_grundy.mi`](sprague_grundy.mi) · Tests: [`sprague_grundy_test.mi`](sprague_grundy_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
