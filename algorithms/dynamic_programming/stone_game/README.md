# Stone game in Miri

Write `stone_game(piles)`, which works out how a two-player game over a row of
stone piles goes when both players play as well as they can. The problem is a
minimax game over intervals, also known as the stone game or the pile-taking
game.

- The row holds piles `piles[0]` to `piles[n - 1]`, each a number of stones.
- The two players take turns. On a turn a player takes the pile at either end
  of the row, and adds its stones to their own score. The game ends when the
  row is empty.
- Both players play to finish with the largest score they can, so the game is
  zero-sum: what matters is the first player's score less the second player's,
  the margin.
- Return an `Opening` holding the margin the first player can force, `margin`,
  and the position of the pile they should take first, `first_pile`: 0 for the
  leftmost pile or the last position for the rightmost. A positive margin is a
  win for the first player; a negative one is a win for the second.
- Of two openings that give the same margin, take the left pile.
- With no piles the margin is 0 and there is no first pile.
- Each pile must be zero or more stones; a negative pile stops the program.
- Use dynamic programming over the runs of piles left in the row, in O(n^2)
  time and space for n piles.
- The list passed in is left as it was.

---

Solution: [`stone_game.mi`](stone_game.mi) · Tests: [`stone_game_test.mi`](stone_game_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
