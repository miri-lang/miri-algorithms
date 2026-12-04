# 0/1 knapsack in Miri

Write `knapsack_01(items, capacity)`, the 0/1 knapsack problem: each `Item`
has a `weight` and a `value`, each may be packed at most once, and the packed
weights must add up to at most `capacity`. Return a `Packing`: the most
`value` the knapsack can hold and the positions in `items` of the items
`chosen`, in ascending order.

- Weights are not negative; an item of weight zero fits in any knapsack.
- When packing an item or leaving it out reaches the same value, leave it
  out, so an item that adds nothing is never packed.
- With no items, or a capacity of zero and no weightless items, nothing is
  packed and the value is zero. The capacity must not be negative.
- Use dynamic programming in O(n * capacity) time for n items. The values
  need only one row indexed by capacity; the table of take-or-leave
  decisions, one per item and capacity, is what lets the chosen items be read
  back.

---

Solution: [`knapsack_01.mi`](knapsack_01.mi) · Tests: [`knapsack_01_test.mi`](knapsack_01_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
