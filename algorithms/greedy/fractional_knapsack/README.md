# Fractional knapsack in Miri

A knapsack holds at most `capacity` units of weight. Each `Item` has an
integer `value` and `weight`, and may be cut: any fraction of an item can be
packed, weighing and worth that fraction of the whole.

Write `fractional_knapsack(items, capacity)`, which returns, as a `float`, the
largest total value that fits in the knapsack.

- Use the greedy rule: pack the items in order of value per unit of weight,
  densest first, cutting only the first one that no longer fits whole.
- No items, or a capacity of zero, carry a value of `0.0`.
- A negative capacity, an item weighing less than one, or an item with a
  negative value stops the program.
- The caller's list is left as it was.
- The running time is O(n log n).

---

Solution: [`fractional_knapsack.mi`](fractional_knapsack.mi) · Tests: [`fractional_knapsack_test.mi`](fractional_knapsack_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
