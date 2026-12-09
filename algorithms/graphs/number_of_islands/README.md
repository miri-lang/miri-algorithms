# Number of islands in Miri

Count the islands on a map: the connected regions of land in a grid, also
known as counting connected components of a grid.

The map is a list of rows, each row a list of `bool` of the same length;
`map[r][c]` is `true` when the cell in row `r`, column `c` is land and
`false` when it is water. Two land cells belong to the same island when one
can be reached from the other by stepping up, down, left or right over land.
Cells that meet only at a corner are not connected.

Write `number_of_islands(map)`, returning the number of islands. A map with no
land has none, and so has an empty map. The caller's map is left unchanged.

The count runs in O(rows × columns) time and must not recurse once per cell,
so that an island as large as the whole map can be counted.

---

Solution: [`number_of_islands.mi`](number_of_islands.mi) · Tests: [`number_of_islands_test.mi`](number_of_islands_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
