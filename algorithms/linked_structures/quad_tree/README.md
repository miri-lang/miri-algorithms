# Quadtree in Miri

Also called a point-region quadtree. Write `QuadTree`, a set of integer points
in a square, split into four quadrants at each level so that a rectangle of
points, or the point nearest to a target, is found by visiting only the parts
of the square that can hold an answer.

- `QuadTree(side, capacity)` creates an empty tree over the square whose
  coordinates run from 0 to `side` - 1. `side` must be a power of two, and a
  leaf splits once it holds more than `capacity` points, which must be at least
  1. Any other argument stops the program.
- `insert(point)` stores a point and returns `true`. A point that is already
  stored changes nothing and returns `false`. A point outside the square stops
  the program.
- `contains(point)` returns whether the point is stored. A point outside the
  square is not stored.
- `length()` returns how many distinct points are stored.
- `points_in(rectangle)` returns every stored point inside the rectangle, both
  edges included, in no particular order. A rectangle whose low corner is
  beyond its high corner in either direction is empty.
- `nearest(target)` returns the stored point nearest to `target` by straight-line
  distance, or `None` when the tree is empty. The target need not lie inside the
  square. Between points at equal distance, the one with the smaller x wins, and
  then the smaller y.

Insert and contains take time proportional to the depth of the tree, which is
at most log2 of the side, plus the size of one leaf. A rectangle query takes
time proportional to the cells it overlaps. A nearest-point query visits the
cells that might hold a closer point: a few for spread-out points, and all of
them in the worst case.

---

Solution: [`quad_tree.mi`](quad_tree.mi) · Tests: [`quad_tree_test.mi`](quad_tree_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
