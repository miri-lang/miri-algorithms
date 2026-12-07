# Hash set in Miri

Write `HashSet<T>`, a set of distinct elements backed by a hash table, for
any element type that can be hashed and compared for equality. Build the
table yourself rather than wrapping a set from the standard library.

- `add(element)` adds an element and returns whether it was new; adding an
  element already present changes nothing.
- `remove(element)` removes an element and returns whether it was present.
- `contains(element)` reports whether the element is in the set.
- `elements()` returns every element once, in no particular order.
- `length()` and `is_empty()` report how many elements are held.
- `union(other)`, `intersection(other)` and `difference(other)` return a new
  set and leave both operands as they were: the elements in either set, the
  elements in both, and the elements of this set that are not in `other`.
- `is_subset_of(other)` reports whether every element of this set is in
  `other`; the empty set is a subset of every set, and every set is a subset
  of itself.

`add`, `remove` and `contains` take O(1) expected time. The set operations
take time linear in the sizes of the two sets.

---

Solution: [`hash_set.mi`](hash_set.mi) · Tests: [`hash_set_test.mi`](hash_set_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
