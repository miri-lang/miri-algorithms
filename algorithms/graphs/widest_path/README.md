# Widest path in Miri

The widest path problem, also called the maximum-bottleneck path problem,
finds the route through a network that can carry the most. Each link has a
capacity, the most a route through it can carry, and a route carries only as
much as its narrowest link allows: its bottleneck. The widest path from a
source is the route whose bottleneck is largest. It answers questions such as
the highest bandwidth route in a network or the largest load that can be sent
from one place to every other.

A directed graph is given as adjacency lists of weighted edges: `graph[v]` is
the list of edges leaving vertex `v`, and the vertices are numbered `0` to
`graph.length() - 1`. Each edge is a `WeightedEdge` with two fields: `target`,
the vertex it ends at, and `weight`, its capacity, a whole number. Parallel
edges and self-loops are allowed.

Define the `WeightedEdge` struct and write `widest_capacities(graph, source)`,
where `source` is a vertex. It returns one entry per vertex: the largest
bottleneck of a route from `source` to it, or `None` when no route reaches it.
The source has no link to cross, so its entry is the largest `int`, the value
a route of no links can carry. A route of zero capacity links is still a route:
its bottleneck is `0`.

The search is a variant of Dijkstra's algorithm that takes the largest
bottleneck first, and it runs in O(E log V) time for V vertices and E edges.

---

Solution: [`widest_path.mi`](widest_path.mi) · Tests: [`widest_path_test.mi`](widest_path_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
