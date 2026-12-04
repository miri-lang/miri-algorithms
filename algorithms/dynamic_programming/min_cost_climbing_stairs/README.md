# Min cost climbing stairs in Miri

Each step of a staircase charges a cost to stand on it. A climb starts on the
ground, moves up one or two steps at a time, and ends at the top, one above
the last step. Write `min_cost_climbing_stairs(costs)`, which returns the
cheapest climb: its total cost and the steps it stands on.

- Return a `Climb` holding the `cost` and the indexes of the `steps` stood on,
  in ascending order.
- The first move may land on step 0 or step 1, so an empty staircase and a
  staircase of one step are climbed for nothing, standing on no step.
- Costs may be negative; a negative step is worth standing on.
- Of several cheapest climbs, return the one that arrives at each step it
  stands on, and at the top, by a two-step stride whenever that is as cheap as
  a one-step one.
- The list passed in is left as it was. The sums must fit in an `int`.
- Use dynamic programming in O(n) time. The cost alone needs only two running
  costs; naming the steps needs one stride per step, O(n).

---

Solution: [`min_cost_climbing_stairs.mi`](min_cost_climbing_stairs.mi) · Tests: [`min_cost_climbing_stairs_test.mi`](min_cost_climbing_stairs_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
