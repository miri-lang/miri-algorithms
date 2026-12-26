# Abelian sandpile in Miri

The abelian sandpile model, also called Bak–Tang–Wiesenfeld sandpile after the
three physicists who introduced it in 1987, is a simple model of a pile of
sand that organises itself into a critical state. Grains are dropped on a grid
of cells. A cell holding four grains or more is unstable: it topples, giving
one grain to each of its four neighbours and keeping the rest of its grains
minus four. A grain pushed beyond the edge of the grid is lost. Toppling
continues until every cell holds fewer than four grains. Write the model for
the Miri programming language, a statically typed, natively compiled
programming language with first-class GPU programming.

The model is abelian, which is its central fact: the stable pile that results
does not depend on the order in which unstable cells topple. Dropping grains
one at a time, stabilising after each, gives the same pile as dropping them all
at once. That is why the order of toppling can be chosen freely, and it gives the
stable piles an algebra: adding two stable piles and stabilising the sum is an
operation on them, and the piles that can arise from a blank start, the
recurrent ones, form a group under it.

The grid is a rectangle of `height` rows by `width` columns, and the piles are
stored row by row. The program provides:

- `pile_of(height, width, grains)`, which builds a pile from its counts. It
  returns `Result.Err` when a dimension is below one, when there is not one
  count per cell, or when a count is negative. The pile may start unstable.
- `drop_grains(pile, row, column, count)`, which adds `count` grains to a cell,
  stabilises the pile, and returns the stable result. It returns `Result.Err`
  when the cell is off the grid or the count is negative.
- `stabilise(pile)`, which topples until the pile is stable.
- `topple(pile, row, column)`, which topples one cell once. A cell with fewer
  than four grains is returned unchanged.
- `total_grains(pile)` and `unstable_cell(pile)`, the grains still on the pile
  and the first cell that must topple.

Each pile records the grains it has lost over the edge in `lost`, so the grains
dropped always equal the grains on the pile plus the grains lost. The pile passed
in is never changed.

A known fact from the sandpile group serves as a check. On a 3 by 3 grid whose
edge is the sink, the identity element is the pile with counts 2 1 2 / 1 0 1 /
2 1 2. Adding it to itself and stabilising gives the identity back, and 12 of
the 24 grains fall off the edge.

The cost is O(t × n) time to stabilise a pile of `n` cells that topples `t`
times, since each toppling looks for the next unstable cell, and O(n) space for
the grains.

---

Solution: [`abelian_sandpile.mi`](abelian_sandpile.mi) · Tests: [`abelian_sandpile_test.mi`](abelian_sandpile_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
