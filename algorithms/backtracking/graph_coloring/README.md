# Graph coloring in Miri

Write `graph_coloring(graph, palette)`, which colors the vertices of a graph
with at most `palette` colors so that no edge joins two vertices of the same
color, by backtracking. This is the m-coloring problem; the least m for which
a coloring exists is the graph's chromatic number.

- The graph is undirected and given as adjacency lists: `graph[v]` holds the
  neighbours of vertex `v`, vertices are numbered from zero, and every edge
  is listed under both of its ends.
- Colors are numbered from 0 to `palette - 1`. Return the color of every
  vertex, by vertex number, or `None` when no such coloring exists.
- When several colorings exist, return the least in lexicographic order: the
  one that gives vertex 0 the smallest color it can have, then vertex 1, and
  so on. A path of three vertices with three colors is colored `[0, 1, 0]`.
- A graph with no vertices has the empty coloring, whatever the palette. A
  vertex listed as its own neighbour can never be colored. A palette of zero
  colors cannot color any vertex.
- The problem is NP-complete for three colors or more, so the search may take
  exponential time; prune it by never offering a vertex a color more than one
  above the largest used so far, and keep O(V) memory.
- Leave the caller's graph unchanged.

---

Solution: [`graph_coloring.mi`](graph_coloring.mi) · Tests: [`graph_coloring_test.mi`](graph_coloring_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
