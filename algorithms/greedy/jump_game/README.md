# Jump game in Miri

Each position of a list of numbers holds the longest jump forward that may
be made from it; any shorter jump, down to one position, is allowed as well.
Starting at the first position, the goal is the last.

Write two functions:

- `can_reach_end(jumps)` returns whether the last position can be reached.
- `fewest_jumps(jumps)` returns the fewest jumps that reach it, or `None`
  when it cannot be reached.

At the edges:

- Every length is zero or more; a zero is a position nothing leaves from.
- A list with one position is already at the end: reachable, in no jumps.
  An empty list has no end to reach: `false` and `None`.
- A longest jump that would go past the last position still reaches it,
  since a shorter jump may be taken.
- From 2, 3, 1, 1, 4 the end is two jumps away (to the 3, then to the end);
  from 3, 2, 1, 0, 4 every path lands on the 0, so the end cannot be reached.

Both run in one pass: O(n) time and O(1) extra space. Taking the longest
jump each time is not enough for `fewest_jumps`; follow, jump by jump, how
far the positions reached so far can lead. The caller's list is left as it
was.

---

Solution: [`jump_game.mi`](jump_game.mi) · Tests: [`jump_game_test.mi`](jump_game_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
