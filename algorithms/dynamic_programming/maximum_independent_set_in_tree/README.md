# Maximum weight independent set in a tree in Miri

Also called the maximum-weight independent set problem on a tree. Write
`maximum_weight_independent_set(weights, neighbors, root)`. The tree has the
vertices `0` up to the number of `weights`; `neighbors[v]` lists the vertices
joined to `v` by an edge, and every edge is listed at both of its ends. Return
an `IndependentSet`: the greatest total weight of a set of vertices no two of
which are joined by an edge, and those vertices in ascending order.

- The tree is rooted at `root`, which must be a vertex. The answer does not
  depend on the root; the chosen vertices may.
- Weights may be negative. A vertex with a negative weight is never chosen.
- When taking a vertex and leaving it out give the same weight, leave it out.
- With no vertices the set is empty, and `root` is not used.
- The lists must describe a tree: each edge listed at both ends, no cycle, and
  every vertex reachable from `root`. A root that is not a vertex, a missing
  neighbor list, or lists that are not a tree stop the program.
- Trees of a few thousand vertices, such as a long path, must work without
  deep recursion. The time is O(n) for n vertices.

---

Solution: [`maximum_independent_set_in_tree.mi`](maximum_independent_set_in_tree.mi) · Tests: [`maximum_independent_set_in_tree_test.mi`](maximum_independent_set_in_tree_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
