# Next permutation in Miri

Write `next_permutation(items)`, which returns the arrangement of the
elements of `items` that comes right after it in lexicographic order, the
order a dictionary would list the arrangements in.

- When `items` is already the last arrangement, in descending order, there is
  no next one: return `None`. An empty or single-element list has none.
- Equal elements are not told apart, so starting from the ascending order and
  asking repeatedly visits each distinct arrangement exactly once: 6 for
  `1, 2, 3`, but 3 for `1, 1, 2`.

It works for any element type that can be compared. It takes O(n) time and
constant space beyond the returned list, without generating the other
arrangements. The list passed in is left as it was.

---

Solution: [`next_permutation.mi`](next_permutation.mi) · Tests: [`next_permutation_test.mi`](next_permutation_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
