# Minimum number of arrows to burst balloons in Miri

Also called the minimum number of points that stab a set of intervals. Each
`Balloon` spans the closed interval of a line from `start` to `end`, both
included. An arrow shot at a point bursts every balloon whose interval holds
that point, at its ends as well as inside.

Write `arrows_to_burst(balloons)`, which returns the points at which to shoot
as few arrows as possible so that every balloon is burst, in increasing
order.

- Use the greedy rule: take the balloons in order of where they end, and
  shoot an arrow at the end of each balloon that no earlier arrow has burst.
- No balloons need no arrows; coordinates may be negative.
- A balloon that ends before it starts stops the program.
- The caller's list is left as it was.
- The running time is O(n log n).

---

Solution: [`minimum_arrows_for_intervals.mi`](minimum_arrows_for_intervals.mi) · Tests: [`minimum_arrows_for_intervals_test.mi`](minimum_arrows_for_intervals_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
