# Kosaraju's strongly connected components in Miri

Two vertices of a directed graph are strongly connected when each can reach
the other along the edges. This relation splits the vertices into groups, the
strongly connected components. Find them with Kosaraju's algorithm, also
called the Kosaraju–Sharir algorithm: one depth-first search of the graph
records the order in which the vertices finish, and a second search over the
graph with every edge reversed, taking the vertices in the reverse of that
order, collects one component at a time.

The graph is given as adjacency lists: `graph[v]` is the list of vertices that
the edges leaving `v` lead to, and the vertices are numbered `0` to
`graph.length() - 1`. The graph may hold cycles, self-loops and parallel
edges.

Write `strongly_connected_components(graph)`, which returns the components as
a list of lists of vertices. Every vertex appears in exactly one component.
Each component lists its vertices in ascending order, and the components are
ordered by their smallest vertex.

- A vertex on no cycle is a component on its own, with or without a
  self-loop.
- An empty graph has no components.
- A long path must not exhaust the call stack: keep the first search's path
  in a list rather than in recursion.
- The caller's graph is left unchanged.

Both searches together run in O(V + E).

---

Solution: [`strongly_connected_components_kosaraju.mi`](strongly_connected_components_kosaraju.mi) · Tests: [`strongly_connected_components_kosaraju_test.mi`](strongly_connected_components_kosaraju_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
