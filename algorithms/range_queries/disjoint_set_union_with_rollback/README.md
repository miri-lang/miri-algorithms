# Disjoint-set union with rollback in Miri

A disjoint-set union (also called union-find) keeps the vertices of a graph
partitioned into sets, joins two sets on request, and says whether two vertices
share a set. This version can also undo: it remembers each union, and a rollback
restores the sets as they were at an earlier snapshot. The unions are undone
most recent first, as on a stack. Offline dynamic connectivity and divide and
conquer over time both rely on this.

Write a class `RollbackDisjointSets` with these members. Vertices are numbered
`0` to `count - 1`.

- `RollbackDisjointSets(count)` creates `count` sets, each holding one vertex. A
  negative `count` stops the program.
- `find(vertex)` returns the root of the set that holds `vertex`. Vertices in one
  set give the same root.
- `connected(first, second)` returns whether the two vertices share a set.
- `union(first, second)` joins their sets and returns `true`. When they were
  already in one set it returns `false` and changes nothing, and that call is not
  recorded.
- `snapshot()` returns a number that marks the current state: the count of
  unions recorded so far.
- `rollback(snapshot)` undoes every union made after that snapshot was taken,
  most recent first. Afterwards `snapshot()` returns the same value again, every
  `find` returns the root it returned at that snapshot, and `connected` answers as
  it did then. A snapshot stays valid until a rollback goes below it.

A vertex that is not in `0` to `count - 1` stops the program. A snapshot that is
negative, or later than the current one, stops the program. A structure with no
vertices has no unions to undo, so `snapshot()` is `0` and `rollback(0)` does
nothing.

Each union, find and connected check costs O(log n), since without path
compression a tree is only as shallow as union by size keeps it. A snapshot costs
O(1), and each union that a rollback undoes costs O(1).

---

Solution: [`disjoint_set_union_with_rollback.mi`](disjoint_set_union_with_rollback.mi) · Tests: [`disjoint_set_union_with_rollback_test.mi`](disjoint_set_union_with_rollback_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
