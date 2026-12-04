# Unbounded knapsack in Miri

Write `knapsack_unbounded(items, capacity)`, the unbounded knapsack problem,
also called the knapsack with repetition: each `Item` has a `weight` and a
`value`, any number of copies of each may be packed, and the packed weights
must add up to at most `capacity`. Return a `Packing`: the most `value` the
knapsack can hold and how many `copies` of each item are packed, listed by the
item's position in `items`.

- Every weight is positive. The knapsack need not be filled exactly: room
  that no item fits stays unused.
- An item that adds nothing is never packed. Of several best packings, return
  the one found by stepping back from the full capacity and preferring, at
  each step, an unused unit of room and then the item listed first.
- With no items, or a capacity of zero, nothing is packed and the value is
  zero. The capacity must not be negative.
- Use dynamic programming in O(n * capacity) time for n items, keeping one
  row of values and one row of the items that end them: O(capacity + n)
  space.

---

Solution: [`knapsack_unbounded.mi`](knapsack_unbounded.mi) · Tests: [`knapsack_unbounded_test.mi`](knapsack_unbounded_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
