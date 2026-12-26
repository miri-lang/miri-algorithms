# Permutation cycles in Miri

Write the four functions that describe a permutation of the values 0 to n − 1,
given as a list in which position i holds the value that i is sent to. Following
the permutation from any value eventually returns to it, so the values split
into disjoint cycles. This decomposition is also called the cycle structure of
the permutation.

- `permutation_cycles` returns the cycles. Each cycle lists its values in the
  order the permutation visits them, starting from its smallest value, and the
  cycles are in order of that smallest value. A value sent to itself is a cycle
  of length 1.
- `permutation_order` returns the order of the permutation: the least number
  of times applying it gives the identity. It is the least common multiple of
  the cycle lengths.
- `permutation_sign` returns 1 for an even permutation and −1 for an odd one.
  A permutation is odd when it is a product of an odd number of swaps of two
  values.
- `permutation_inverse` returns the inverse permutation, the one that sends
  each value back to where it came from.

Each function returns an optional result. All four are `None` when the list is
not a permutation of 0 to n − 1 (a value repeated, missing or out of range).
`permutation_order` is also `None` when the order does not fit in an `int`.
The empty list has no cycles, order 1, sign 1, and is its own inverse. None of
the functions changes the list it is given.

The cost is O(n) time for the cycles, the sign and the inverse, and O(n log n)
at most for the order, with O(n) space.

---

Solution: [`permutation_cycles.mi`](permutation_cycles.mi) · Tests: [`permutation_cycles_test.mi`](permutation_cycles_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
