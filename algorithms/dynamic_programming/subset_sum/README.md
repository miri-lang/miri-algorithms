# Subset sum in Miri

Write `subset_sum(items, target)`, which decides whether some of the numbers
in `items` add up to exactly `target`, and returns the numbers that do. The
problem is also called the subset-sum problem; it is the decision behind the
0/1 knapsack.

- Return the subset as a list, its elements in the order they appear in
  `items`, or `None` when no subset adds up to the target. When several
  subsets do, any one of them may be returned.
- Every item is zero or more, and each item is used at most once; equal items
  are separate items, so `[5, 5]` reaches 10 and `[5]` does not.
- The empty subset adds up to zero, so a target of zero is always reached,
  even from an empty list. A negative target is never reached.
- Use dynamic programming in O(n * t) time for n items and a target t, and
  keep only one row of the table: O(t) space, while still returning the
  subset itself.
- The list passed in is left as it was.

---

Solution: [`subset_sum.mi`](subset_sum.mi) · Tests: [`subset_sum_test.mi`](subset_sum_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
