# Convex hull trick in Miri

Also called convex hull optimization, the technique that speeds up a dynamic
programme whose cost is a minimum over lines. Write
`minimum_segment_cost(values, offset)`, which splits a list of non-negative
integers into consecutive segments and returns the least total cost, where a
segment whose values add up to `s` costs `(s + offset)` squared.

- The values and the offset must not be negative; a negative one stops the
  program. An empty list costs 0. The list passed in is not changed.
- The same technique is exposed on its own as the class `LowerEnvelope`, with
  two methods:
  - `add_line(slope, intercept)` adds the line `y = slope * x + intercept`.
    Slopes must not increase from one line to the next, or the program stops.
    A line whose slope equals the last one keeps the lower intercept.
  - `query(x)` returns the least value at `x` of the lines added so far. The
    queries must not decrease, and a query with no lines stops the program.
- Time O(n) for n values, and space O(n) for the lines.

---

Solution: [`convex_hull_trick.mi`](convex_hull_trick.mi) · Tests: [`convex_hull_trick_test.mi`](convex_hull_trick_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
