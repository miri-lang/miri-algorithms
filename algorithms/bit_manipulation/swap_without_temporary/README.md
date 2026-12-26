# Swap without a temporary in Miri

Write two swaps of a pair of values that need no third variable to hold one
of them while the other is written. They are the exclusive-or swap and the
add-and-subtract swap.

- `xor_swap(first, second)` takes two `u64` and returns them exchanged, as the
  pair `(second, first)`. It works in three exclusive-or steps: `a ^= b`,
  `b ^= a`, `a ^= b`, written here with plain assignments. It is correct for
  equal values and for the extremes of the type.
- `add_subtract_swap(first, second)` takes two `int` and returns them exchanged,
  as `(second, first)`, using a sum and two differences. Caveat: the sum
  `first + second` must fit in an `int`. Miri stops the program on integer
  overflow instead of wrapping, so a larger sum is not handled; use `xor_swap`
  for such values.

The cost is O(1) time and O(1) space for both.

---

Solution: [`swap_without_temporary.mi`](swap_without_temporary.mi) · Tests: [`swap_without_temporary_test.mi`](swap_without_temporary_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
