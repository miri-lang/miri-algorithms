# Jacobi iteration for heat diffusion in Miri

Jacobi iteration solves the steady flow of heat across a flat plate. The plate
is a grid of cells. Its outer edge is held at fixed temperatures, and every
interior cell is repeatedly set to the average of its four neighbours. Once the
temperatures stop changing, the plate is in its steady state. The method is
named after Carl Gustav Jacob Jacobi. Write it in the Miri programming
language, a statically typed, natively compiled programming language with
first-class GPU programming.

Write `relax(initial, width, height, tolerance, limit)`:

- `initial` holds the temperatures of the plate as a flat list of
  `width * height` values, row by row, so the cell in column `x` and row `y`
  is at index `y * width + x`. Cells on the outer edge are fixed: they keep
  their values throughout. The interior cells are updated.
- One sweep sets each interior cell to the average of the four cells above,
  below, left and right of it, read from the grid before the sweep. The edge
  cells are copied across unchanged.
- The sweeps repeat until the largest change made by a sweep is at most
  `tolerance`, and the grid after the last sweep is returned.
- It returns an error when the grid does not hold `width * height` values or a
  side is negative, when `tolerance` is negative, when `limit` is below 1, or
  when the grid has not settled after `limit` sweeps.
- A grid with no interior, one row or one column high or wide, is all edge, so
  it is already steady. An empty grid stays empty.

The initial list is not changed. The largest change is measured after each
sweep, one value at a time.

Each interior cell of a sweep depends only on the grid from before the sweep,
never on a cell that the same sweep has already updated. So all interior cells
can be updated at the same time, one per pass of a two-dimensional loop, and
each pass reads only the old grid and writes only its own cell of the new one.
The sweeps themselves must run in order, since each needs the result of the
one before, and the largest change is a reduction that is summed by a plain
loop.

---

Solution: [`jacobi_iteration.mi`](jacobi_iteration.mi) · Tests: [`jacobi_iteration_test.mi`](jacobi_iteration_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
