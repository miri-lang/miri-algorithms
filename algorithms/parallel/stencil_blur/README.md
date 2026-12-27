# Stencil blur in Miri

A stencil computes each output value from a fixed pattern of input values
around the same position: a blur, an edge detector and a heat step are all
stencils. A blur averages each value with its neighbours, so the picture or
signal looks softer. It is also called a box blur or a moving average. Write
it in the Miri programming language, a statically typed, natively compiled
programming language with first-class GPU programming.

Write two blurs, both with the same rule at the edges:

- `three_point_blur(values)` takes a list of numbers and returns a list of the
  same length, where element `i` is the average of `values[i - 1]`,
  `values[i]` and `values[i + 1]`. An element beyond either end of the list is
  taken to be the nearest element inside it, so the first and last elements
  average with a copy of themselves. A list of one element is unchanged, and an
  empty list stays empty.
- `box_blur(pixels, width, height)` takes a grid of numbers stored row by row,
  as a flat list of `width * height` values, and returns the grid of the same
  size where each value is the average of the nine values in the 3 by 3 square
  around it. Squares that reach past the edge use the nearest edge values in
  the same way. A grid with the wrong number of values for its size is an error,
  and so is a size with a negative side.

Neither input list is changed. The edge rule means that a constant signal or
image stays constant, including at the edges.

Every output value depends only on input values, never on another output
value, so each one can be computed at the same time as the others. A blur that
rewrote its input in place would be different: a value would then be averaged
with neighbours that another pass had already changed. The blurs here read
only the input buffer and write a separate output buffer, so every pass is
independent of every other.

---

Solution: [`stencil_blur.mi`](stencil_blur.mi) · Tests: [`stencil_blur_test.mi`](stencil_blur_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
