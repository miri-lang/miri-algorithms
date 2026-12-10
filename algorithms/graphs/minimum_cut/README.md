# Minimum s-t cut in Miri

A minimum cut separates a source vertex from a sink vertex by removing the
cheapest set of pipes, where the cost of a pipe is its capacity. It is the
dual of the maximum flow problem: by the max-flow min-cut theorem, the cheapest
cut costs exactly as much as the largest flow from the source to the sink. The
cut is useful for finding the bottleneck of a network, such as the fewest
links whose failure would disconnect two machines.

The network is a square matrix of capacities: `capacity[u][v]` is the capacity
of the pipe from vertex `u` to vertex `v`, and `0` where there is no pipe. The
vertices are numbered `0` to `capacity.length() - 1`. Capacities are
non-negative integers.

Write `minimum_cut(capacity, source, sink)`. It returns a `MinimumCut` with two
fields:

- `source_side`, the vertices on the source's side of the cut, in ascending
  order. It always contains `source` and never `sink`.
- `pipes`, the pipes that leave the source's side. Each is a `Pipe` with the
  fields `upstream` (on the source's side) and `downstream` (on the other side).
  Only pipes with a positive capacity count.

The sum of the capacities of `pipes` equals the maximum flow from `source` to
`sink`. When `sink` cannot be reached from `source`, `pipes` is empty and
`source_side` holds every vertex the source can reach. The source and the sink
must be different vertices; any other pair is an error. The matrix passed in
is not changed. When several cuts are equally cheap, any of them may be
returned.

It runs in O(V^3 E) time, where E is the number of pipes, and O(V^2) space.

---

Solution: [`minimum_cut.mi`](minimum_cut.mi) · Tests: [`minimum_cut_test.mi`](minimum_cut_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
