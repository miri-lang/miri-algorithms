# Disjoint-set union in Miri

Also called union-find. Write `DisjointSetUnion`, a structure that keeps the
elements 0 to n - 1 divided into sets that never overlap. It answers which set
an element is in, joins two sets, and reports how large a set is and how many
sets there are. At the start every element is a set of its own.

- `DisjointSetUnion(count)` creates `count` sets, one per element, in O(n).
- `find(element)` returns a representative of the set that holds `element`.
  Two elements are in the same set exactly when their representatives are
  equal.
- `union(first, second)` joins the sets of the two elements and returns `true`
  when they were in different sets. When they were already in the same set it
  returns `false` and changes nothing.
- `connected(first, second)` returns whether the two elements are in the same
  set.
- `size_of(element)` returns the number of elements in the set that holds
  `element`.
- `number_of_sets()` returns how many sets there are.

Each of `find`, `union`, `connected` and `size_of` costs O(alpha(n)) amortised,
where alpha is the inverse Ackermann function, which is at most 4 for any input
that fits in memory. Every element must lie in 0 to `count` - 1; any other
element stops the program.

---

Solution: [`disjoint_set_union.mi`](disjoint_set_union.mi) · Tests: [`disjoint_set_union_test.mi`](disjoint_set_union_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
