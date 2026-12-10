# Dinic's maximum flow in Miri

Dinic's algorithm finds the maximum flow from a source vertex to a sink vertex
through a network of pipes, each pipe carrying at most its capacity. It is
also called Dinitz's algorithm. Where the simpler Edmonds-Karp method pushes
flow one shortest path at a time, Dinic's pushes a whole blocking flow through
every shortest path length before measuring again, so it is usually much
faster on networks with many paths.

The network is a square matrix of capacities: `capacity[u][v]` is the capacity
of the pipe from vertex `u` to vertex `v`, and `0` where there is no pipe. The
vertices are numbered `0` to `capacity.length() - 1`. Capacities are
non-negative integers.

Write `max_flow(capacity, source, sink)`. It returns the largest total flow
that can leave `source` and arrive at `sink`, respecting every capacity and
conserving flow at every other vertex. If no path leads from `source` to
`sink`, the answer is `0`. The source and the sink must be different vertices;
any other pair is an error. The matrix passed in is not changed.

It runs in O(V^2 E) time in general, where E is the number of pipes, and
O(V^2) space.

---

Solution: [`dinic.mi`](dinic.mi) · Tests: [`dinic_test.mi`](dinic_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
