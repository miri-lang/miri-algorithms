# Euler tour of a rooted tree in Miri

An Euler tour (also called a depth-first numbering) lists the vertices of a
rooted tree in the order a depth-first walk first reaches them. Each vertex gets
an entry time, its place in that list, and an exit time, the largest entry time
among the vertices below it. Every subtree is then one unbroken range of times,
so questions about subtrees become questions about ranges of an array. Two uses
follow: an ancestor test in constant time, and subtree sums that stay correct
while values change, through a Fenwick tree.

Write two classes.

`EulerTour` is built from a rooted tree and answers times:

- `EulerTour(adjacency, root)` roots the tree at `root`. The tree is given as
  adjacency lists: `adjacency[v]` holds the neighbours of vertex `v`, for the
  vertices `0` to `count - 1` where `count` is the length of `adjacency`. Each
  edge is listed at both of its ends. A `root` that is not a vertex, or lists
  that do not describe one tree on all the vertices, stop the program. The
  adjacency lists are not changed.
- `vertex_count()` returns the number of vertices.
- `entry_time(vertex)` returns the time at which the walk first reaches `vertex`.
  The root has time `0`, and the entry times are the numbers `0` to `count - 1`,
  each used once. The walk visits the children of a vertex in an order of its
  choosing, so the times of two different trees may differ.
- `exit_time(vertex)` returns the largest entry time of a vertex in the subtree of
  `vertex`. For a leaf it equals the entry time.
- `is_ancestor(ancestor, vertex)` returns whether `ancestor` is `vertex` or lies
  above it on the path to the root.

The vertices of the subtree of `v` are exactly the vertices whose entry time lies
between `entry_time(v)` and `exit_time(v)`, both included.

`SubtreeSums` holds one integer value per vertex and keeps the sum of each
subtree:

- `SubtreeSums(tour, values)` holds `values[v]` on vertex `v`. `values` must have
  one entry per vertex, or the program stops. The list passed in is not changed.
- `add(vertex, delta)` adds `delta` to the value of one vertex. Values may be
  negative.
- `subtree_sum(vertex)` returns the sum of the values of `vertex` and of every
  vertex below it.

A vertex that is not one of the vertices stops the program. A `FenwickTree` class
is also in the solution file. It sums a range of positions with point updates,
and is the structure behind `SubtreeSums`.

The walk keeps its own stack, so a long path (2000 vertices or more) is handled
without deep recursion. Building the tour costs O(n) time and space. An entry
time, an exit time or an ancestor check costs O(1). A subtree sum or a point
update costs O(log n).

---

Solution: [`euler_tour.mi`](euler_tour.mi) · Tests: [`euler_tour_test.mi`](euler_tour_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
