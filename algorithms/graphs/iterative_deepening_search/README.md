# Iterative deepening search in Miri

Iterative deepening depth-first search (IDDFS) finds a shortest path the way
breadth-first search does, while using only as much memory as a depth-first
search.

A graph is given as adjacency lists: `graph[v]` is the list of neighbours of
vertex `v`, and the vertices are numbered `0` to `graph.length() - 1`. Edges
may be directed, and the graph may hold cycles.

Write `iterative_deepening_search(graph, start, target, max_depth)`. It runs
a depth-first search that may follow at most 0 edges, then at most 1, and so
on up to `max_depth`, and stops at the first limit under which it reaches
`target`. It returns that path as the list of its vertices from `start` to
`target`, or `None` when no path of at most `max_depth` edges exists.

- The path returned has the fewest edges possible. Among paths of equal
  length, it is the one the depth-first search meets first, following each
  vertex's edges in the order they are listed.
- When `start` is `target`, the path is that one vertex.
- The search keeps no set of visited vertices: its memory is proportional to
  the depth of the path, not to the size of the graph. The depth limit is
  what keeps it from following a cycle forever.

For a branching factor `b` and a shortest path of `d` edges, it runs in
O(b^d) time and O(d) space.

---

Solution: [`iterative_deepening_search.mi`](iterative_deepening_search.mi) · Tests: [`iterative_deepening_search_test.mi`](iterative_deepening_search_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
