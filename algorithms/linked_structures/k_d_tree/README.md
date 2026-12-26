# k-d tree in Miri

Also called a 2-d tree. Write `KdTree`, a tree over points in the plane that
answers nearest-neighbour and rectangle queries without looking at every point.
The tree is built from a list of points, and points can be added to it later.

- `KdTree(points)` builds a balanced tree holding the points of the list, which
  is not changed. The points are split at their median along x at the root, along
  y one level down, and so on, alternating. An empty list gives an empty tree.
- `length()` returns how many points are stored, counting repeats.
- `insert(point)` adds one more copy of `point`. A point that is already stored
  is stored again and reported once for each copy.
- `nearest(target)` returns the stored point nearest to `target` by straight-line
  distance, or `None` when the tree is empty. The target need not be a stored
  point. Between points at equal distance, the one with the smaller x wins, and
  then the smaller y.
- `points_in(rectangle)` returns every stored point inside `rectangle`, both edges
  included, with repeats, in no particular order. A rectangle whose low corner is
  beyond its high corner in either direction is empty.

A tree of n points takes O(n log^2 n) time to build, since each level sorts its
points, and O(n) space. An insert into a balanced tree takes O(log n). A
nearest-neighbour or range query takes O(log n) on points spread out evenly, and
visits every point in the worst case.

---

Solution: [`k_d_tree.mi`](k_d_tree.mi) · Tests: [`k_d_tree_test.mi`](k_d_tree_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
