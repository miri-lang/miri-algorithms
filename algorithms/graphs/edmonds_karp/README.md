# Edmonds-Karp maximum flow in Miri

The maximum flow problem asks how much can be sent from a source vertex to a
sink vertex through a network of pipes, each pipe carrying at most its
capacity. Edmonds-Karp, also called the Ford-Fulkerson method with
breadth-first search, answers it by repeatedly pushing flow along a shortest
path that still has room, and it is the standard first algorithm for the
problem.

The network is a square matrix of capacities: `capacity[u][v]` is the capacity
of the pipe from vertex `u` to vertex `v`, and `0` where there is no pipe. The
vertices are numbered `0` to `capacity.length() - 1`. Capacities are
non-negative integers.

Write `max_flow(capacity, source, sink)`. It returns the largest total flow
that can leave `source` and arrive at `sink`, respecting every capacity and
conserving flow at every other vertex. If no path leads from `source` to
`sink`, the answer is `0`. The source and the sink must be different vertices;
any other pair is an error. The matrix passed in is not changed.

It runs in O(V^3 E) time, where E is the number of pipes, and O(V^2) space.

---

Solution: [`edmonds_karp.mi`](edmonds_karp.mi) · Tests: [`edmonds_karp_test.mi`](edmonds_karp_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
