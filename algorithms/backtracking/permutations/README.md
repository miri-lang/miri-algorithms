# Permutations in Miri

Write `permutations(items)`, which returns every arrangement of a list, using
Heap's algorithm: each arrangement is produced from the one before it by
swapping exactly two items.

- Return all n! permutations of a list of n items, as a list of lists. Equal
  items are not merged: `[5, 5]` has two permutations, both `[5, 5]`.
- The order is the one Heap's algorithm gives when it arranges the first
  k - 1 items before moving an item into place k, swapping place i with the
  last for an even k and place 0 with the last for an odd k. The first
  permutation is the input itself; for `[1, 2, 3]` the result is `[1, 2, 3]`,
  `[2, 1, 3]`, `[3, 1, 2]`, `[1, 3, 2]`, `[2, 3, 1]`, `[3, 2, 1]`.
- The empty list has one permutation, the empty list.
- Work for any element type, and leave the caller's list unchanged.
- Cost: O(n) work per permutation, O(n) of recursion depth.

---

Solution: [`permutations.mi`](permutations.mi) · Tests: [`permutations_test.mi`](permutations_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
