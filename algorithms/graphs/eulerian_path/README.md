# Eulerian path in Miri

Find a walk through a directed graph that uses every edge exactly once: an
Eulerian path, also called an Eulerian trail, or an Eulerian circuit when it
ends where it started. Hierholzer's algorithm finds one in linear time.

The graph is given as adjacency lists: `graph[v]` lists, for each edge leaving
vertex `v`, the vertex it leads to, and the vertices are numbered `0` to
`graph.length() - 1`. The graph may hold self-loops and parallel edges, and
each of them is an edge to be used once.

Write `eulerian_path(graph)`, returning the walk as the list of vertices it
passes, with one more vertex than there are edges, or `None` when no such walk
exists. A walk exists exactly when every edge can be reached from its start
and the edges are balanced: every vertex has as many edges in as out, except
that one vertex may have one more out than in and one vertex one more in than
out.

The result is fixed by two rules, so that it can be checked exactly:

- The walk starts at the vertex with one more edge out than in when there is
  one; otherwise it starts, and ends, at the first vertex with an edge.
- Hierholzer's walk takes the unused edges of a vertex in the order they are
  listed.

A graph without edges has the walk made of vertex `0` alone; a graph without
vertices has the empty walk. The caller's graph is left unchanged, and the
search runs in O(V + E) time.

---

Solution: [`eulerian_path.mi`](eulerian_path.mi) · Tests: [`eulerian_path_test.mi`](eulerian_path_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
