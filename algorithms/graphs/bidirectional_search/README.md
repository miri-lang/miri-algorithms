# Bidirectional search in Miri

Bidirectional breadth-first search finds the distance between two vertices
by searching from both of them at once and stopping where the two searches
meet.

An undirected graph is given as adjacency lists: `graph[v]` is the list of
neighbours of vertex `v`, every edge is listed at both of its ends, and the
vertices are numbered `0` to `graph.length() - 1`. The graph may hold cycles
and be split into several components.

Write `bidirectional_distance(graph, source, target)`. It returns the number
of edges on a shortest path between `source` and `target`, or `None` when no
path joins them. A vertex is `0` edges from itself.

Run one breadth-first search from `source` and one from `target`, a whole
level at a time, always advancing the side whose frontier is smaller, and
stop as soon as one side reaches a vertex the other side has already
reached. The search must stop early in that way: on a graph where every
vertex has `b` neighbours and the answer is `d`, it examines on the order of
`b^(d/2)` vertices rather than `b^d`. In the worst case it runs in O(V + E).

---

Solution: [`bidirectional_search.mi`](bidirectional_search.mi) · Tests: [`bidirectional_search_test.mi`](bidirectional_search_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
