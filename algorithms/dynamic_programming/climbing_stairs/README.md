# Climbing stairs in Miri

Write `climbing_stairs(steps)`, which returns the number of distinct ways to
climb a staircase of `steps` steps when every move climbs either one step or
two. Order matters: `1 + 2` and `2 + 1` are different ways.

- A staircase of no steps is climbed in exactly one way, by making no move.
- The counts grow like the Fibonacci numbers, so they soon leave the range of
  an `int`. Expose the largest staircase whose count still fits as the
  constant `LARGEST_STAIRCASE` (91), and accept `steps` from 0 to it.
- Use dynamic programming in O(n) time, and keep only as much of the table as
  the recurrence reads: two running counts, O(1) space.

---

Solution: [`climbing_stairs.mi`](climbing_stairs.mi) · Tests: [`climbing_stairs_test.mi`](climbing_stairs_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
