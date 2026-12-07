# Sparse set in Miri

Write `SparseSet`, a set of integers drawn from a fixed universe
`0..universe`, where adding, removing, testing membership and clearing the
whole set all take constant time. It is the structure of Briggs and Torczon:
a dense list packs the members together, and a sparse list indexed by value
tells where in the dense list a value would be.

- `SparseSet(universe)` creates an empty set for the integers in
  `0..universe`. A negative universe stops the program.
- `add(value)` adds a value and returns whether it was new. A value outside
  the universe is a programming error and stops the program.
- `remove(value)` removes a value and returns whether it was a member.
- `contains(value)` reports membership; a value outside the universe is never
  a member.
- `clear()` removes every member in O(1), without touching either list.
- `members()` returns the members in the order the dense list keeps them;
  removing a member moves the last one into its place.
- `length()`, `is_empty()` and `universe()` report the size of the set and
  of its universe.

The two lists are set up once, in O(universe) time and space.

---

Solution: [`sparse_set.mi`](sparse_set.mi) · Tests: [`sparse_set_test.mi`](sparse_set_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
