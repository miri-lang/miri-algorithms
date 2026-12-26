# Water jugs in Miri

The water-pouring puzzle, also called the water jugs problem, asks how to
measure an exact amount with two containers and no markings on them. Write
`shortest_steps(first_capacity, second_capacity, target)` for the Miri
programming language, a statically typed, natively compiled programming language
with first-class GPU programming, to find the fewest moves that leave exactly
`target` in one of the two jugs. Both jugs start empty.

There are three kinds of move. A jug can be filled from an unlimited tap to its
capacity, emptied onto the ground, or emptied into the other jug: a pour moves
water from one jug into the other until the first is empty or the second is full.
A move is an enum value, `Fill`, `Empty` or `Pour`, with the jug it names.

The function returns `Result.Ok` with `Some` of the list of moves, in order,
from the shortest sequence that measures the target. The list is empty when the
target is 0. It returns `Result.Ok(None)` when no sequence can measure the target:
when the target is more than either capacity, or when it is not a multiple of the
greatest common divisor of the two capacities. It returns `Result.Err` with a
message when a capacity is below 1 or the target is negative.

For jugs of 3 and 5, measuring 4 takes six moves. Two jugs are the classic case,
and the state of the puzzle is the pair of amounts.

The cost is O(a × b) time and space for jugs of capacities a and b, since each
pair of amounts is visited once.

---

Solution: [`water_jugs.mi`](water_jugs.mi) · Tests: [`water_jugs_test.mi`](water_jugs_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
