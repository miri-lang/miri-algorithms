# Divide and conquer optimization in Miri

Write `divide_and_conquer_optimization(values, groups)`, which splits a row of
values into a fixed number of contiguous groups so that the sum of the squared
group totals is as small as possible. The method is the divide and conquer
optimization of a layered dynamic programme: it finds the same split as trying
every cut, in O(k n log n) time rather than O(k n^2). The problem is also
called partitioning a sequence into groups of least sum of squares.

- The row is `values[0]` to `values[n - 1]`. Each group takes a run of
  consecutive values, and each value belongs to exactly one group.
- A group costs the square of its total, and a split costs the sum of its
  groups' costs. Squared totals favour groups of similar size.
- Return a `Split` holding the least cost, `cost`, and the number of values in
  each group, in order, as `sizes`.
- `groups` must be at least 1 and at most the number of values; every value
  must be zero or more, which keeps the costs in order. Anything else stops the
  program.
- Of several splits of equal cost, choose the one whose last group starts
  earliest, and the same for each group before it.
- Every total and every sum of squares must fit in an `int`.
- The list passed in is left as it was.

---

Solution: [`divide_and_conquer_optimization.mi`](divide_and_conquer_optimization.mi) · Tests: [`divide_and_conquer_optimization_test.mi`](divide_and_conquer_optimization_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
